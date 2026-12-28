# CraftDone - Remote_TX bring-up firmware
# Target: Raspberry Pi Pico WH / RP2040 running MicroPython for Pico W.
# Reads the KY-023 joysticks through the SN74HC4051 and sends UDP packets.

import network
import socket
import time
import ujson
from machine import Pin, ADC

# ------------------------- Configuration -------------------------
WIFI_SSID = "CraftDone-FC"
WIFI_PASSWORD = "CraftDone26"  # Must match Drone_FC/main.py.
DRONE_IP = "192.168.4.1"
DRONE_PORT = 4210
LOCAL_UDP_PORT = 4211
SEND_INTERVAL_MS = 50  # 20 packets per second for initial bench testing.

# Schematic mapping (Remote_TX):
# GP2 = MUX_A, GP3 = MUX_B, GP4 = MUX_C
# GP26 / ADC0 = MUX_Z
# SN74HC4051 channels: CH0=JOY_L_X, CH1=JOY_L_Y,
#                      CH2=JOY_R_X, CH3=JOY_R_Y
# GP7 = ARM_BTN, GP8 = KILL_BTN (active LOW), GP9 = status LED

mux_a = Pin(2, Pin.OUT, value=0)
mux_b = Pin(3, Pin.OUT, value=0)
mux_c = Pin(4, Pin.OUT, value=0)
mux_adc = ADC(Pin(26))
arm_button = Pin(7, Pin.IN, Pin.PULL_UP)
kill_button = Pin(8, Pin.IN, Pin.PULL_UP)
status_led = Pin(9, Pin.OUT, value=0)


def read_mux_channel(channel):
    """Read one 4051 channel (0..7), returning the RP2040 ADC value."""
    mux_a.value(channel & 1)
    mux_b.value((channel >> 1) & 1)
    mux_c.value((channel >> 2) & 1)
    time.sleep_us(200)
    # Discard one conversion after switching the analogue mux channel.
    mux_adc.read_u16()
    return mux_adc.read_u16()


def connect_to_drone():
    try:
        import rp2
        rp2.country("DE")
    except Exception:
        pass

    wlan = network.WLAN(network.WLAN.IF_STA)
    wlan.active(True)
    while not wlan.isconnected():
        try:
            wlan.connect(WIFI_SSID, WIFI_PASSWORD)
        except Exception:
            pass
        start = time.ticks_ms()
        while not wlan.isconnected() and time.ticks_diff(time.ticks_ms(), start) < 15000:
            status_led.value((time.ticks_ms() // 250) & 1)
            time.sleep_ms(100)
        if not wlan.isconnected():
            try:
                wlan.disconnect()
            except Exception:
                pass
            time.sleep_ms(1000)
    status_led.value(1)
    print("Connected to drone AP:", wlan.ifconfig()[0])
    return wlan


wlan = connect_to_drone()
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", LOCAL_UDP_PORT))
sock.setblocking(False)

sequence = 0
last_send = time.ticks_ms()
last_telemetry_print = time.ticks_ms()

print("CraftDone Remote_TX running. Keep the drone's motors disconnected.")

while True:
    if not wlan.isconnected():
        print("Wi-Fi lost; reconnecting...")
        try:
            sock.close()
        except Exception:
            pass
        status_led.value(0)
        wlan = connect_to_drone()
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.bind(("0.0.0.0", LOCAL_UDP_PORT))
        sock.setblocking(False)

    now = time.ticks_ms()
    if time.ticks_diff(now, last_send) >= SEND_INTERVAL_MS:
        # Channel order follows the current schematic labels on the 4051.
        command = {
            "v": 1,
            "seq": sequence,
            "lx": read_mux_channel(0),
            "ly": read_mux_channel(1),
            "rx": read_mux_channel(2),
            "ry": read_mux_channel(3),
            "arm": 1 if arm_button.value() == 0 else 0,
            "kill": 1 if kill_button.value() == 0 else 0,
        }
        try:
            sock.sendto(ujson.dumps(command).encode(), (DRONE_IP, DRONE_PORT))
            sequence = (sequence + 1) & 0x7FFFFFFF
        except OSError as exc:
            print("UDP send error:", exc)
        last_send = now

    # Receive optional status packets from the drone for diagnostics.
    try:
        while True:
            raw, addr = sock.recvfrom(512)
            try:
                status = ujson.loads(raw)
                if time.ticks_diff(now, last_telemetry_print) >= 1000:
                    print("Drone status:", status)
                    last_telemetry_print = now
            except Exception:
                pass
    except OSError:
        pass

    time.sleep_ms(2)
