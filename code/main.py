# CraftDone - Drone_FC bring-up firmware
# Target: Raspberry Pi Pico WH / RP2040 running MicroPython for Pico W.
# IMPORTANT: This is a safe commissioning prototype, NOT flight firmware.
# GP2..GP5 are held LOW. No motor PWM, mixing, or flight controller is implemented.

import network
import socket
import time
import ujson
import struct
from machine import Pin, I2C, ADC

# ------------------------- Configuration -------------------------
WIFI_SSID = "CraftDone-FC"
WIFI_PASSWORD = "CraftDone26"  # Change in BOTH main.py files if desired.
UDP_COMMAND_PORT = 4210

# Schematic mapping (Drone_FC):
# GP0 = IMU_SDA, GP1 = IMU_SCL
# GP2..GP5 = M1..M4 motor gate signals
# GP6 = local ARM jumper input (jumper to GND = enabled)
# GP7 = status LED driver
# GP26 / ADC0 = BAT_SENSE (through 100k/100k divider)

# ---------------------- Safe output state ------------------------
# Set these pins to LOW immediately. The current PCB's direct MOSFET
# gate drive and motor-current layout have not been approved for use.
motor_pins = [Pin(gp, Pin.OUT, value=0) for gp in (2, 3, 4, 5)]
local_arm = Pin(6, Pin.IN, Pin.PULL_UP)
status_led = Pin(7, Pin.OUT, value=0)
battery_adc = ADC(Pin(26))


def set_all_motor_outputs_low():
    for pin in motor_pins:
        pin.value(0)


set_all_motor_outputs_low()


# --------------------------- IMU ---------------------------------
class MPU6050:
    ADDRESS = 0x68

    def __init__(self):
        self.i2c = I2C(0, sda=Pin(0), scl=Pin(1), freq=400000)
        devices = self.i2c.scan()
        if self.ADDRESS not in devices:
            raise OSError("MPU6050 (0x68) not found on I2C0")
        # Wake up; select +/-250 dps gyro and +/-2 g accelerometer ranges.
        self.i2c.writeto_mem(self.ADDRESS, 0x6B, b"\x00")
        time.sleep_ms(100)
        self.i2c.writeto_mem(self.ADDRESS, 0x1A, b"\x03")  # DLPF
        self.i2c.writeto_mem(self.ADDRESS, 0x1B, b"\x00")  # gyro range
        self.i2c.writeto_mem(self.ADDRESS, 0x1C, b"\x00")  # accel range

    def read_raw(self):
        data = self.i2c.readfrom_mem(self.ADDRESS, 0x3B, 14)
        ax, ay, az, temp, gx, gy, gz = struct.unpack(">hhhhhhh", data)
        return {
            "ax": ax, "ay": ay, "az": az,
            "gx": gx, "gy": gy, "gz": gz,
            "temp": temp,
        }


try:
    imu = MPU6050()
    print("MPU6050 detected at 0x68")
except Exception as exc:
    imu = None
    print("IMU unavailable:", exc)


# --------------------------- Wi-Fi -------------------------------
try:
    import rp2
    rp2.country("DE")
except Exception:
    pass

ap = network.WLAN(network.WLAN.IF_AP)
ap.active(False)
ap.config(ssid=WIFI_SSID, key=WIFI_PASSWORD, security=3, channel=6)
ap.active(True)

# RP2 SoftAP normally uses 192.168.4.1.
try:
    print("Drone access point:", ap.ifconfig()[0], "SSID:", WIFI_SSID)
except Exception:
    print("Drone access point active; expected IP 192.168.4.1")

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(("0.0.0.0", UDP_COMMAND_PORT))
sock.setblocking(False)

last_valid_packet = None
last_remote_addr = None
last_telemetry_ms = time.ticks_ms()
remote_command = {"lx": 32768, "ly": 32768, "rx": 32768, "ry": 32768,
                  "arm": 0, "kill": 1, "seq": -1}

print("CraftDone Drone_FC bring-up firmware running. Motors are LOCKED OFF.")

while True:
    now = time.ticks_ms()

    # Receive the most recent valid controller packet.
    try:
        while True:
            raw, addr = sock.recvfrom(256)
            try:
                packet = ujson.loads(raw)
                if packet.get("v") != 1:
                    continue
                axis_values = [int(packet.get(k, -1)) for k in ("lx", "ly", "rx", "ry")]
                if any(v < 0 or v > 65535 for v in axis_values):
                    continue
                remote_command = {
                    "lx": axis_values[0], "ly": axis_values[1],
                    "rx": axis_values[2], "ry": axis_values[3],
                    "arm": 1 if packet.get("arm", 0) else 0,
                    "kill": 1 if packet.get("kill", 0) else 0,
                    "seq": int(packet.get("seq", -1)),
                }
                last_valid_packet = time.ticks_ms()
                last_remote_addr = addr
            except Exception:
                # Ignore malformed or incomplete packets.
                pass
    except OSError:
        pass

    packet_age = 999999 if last_valid_packet is None else time.ticks_diff(now, last_valid_packet)
    failsafe = packet_age > 300
    local_arm_enabled = (local_arm.value() == 0)
    arm_request = (not failsafe and local_arm_enabled and
                   bool(remote_command["arm"]) and not bool(remote_command["kill"]))

    # Explicit safety lock: this prototype has no motor-control path.
    set_all_motor_outputs_low()

    # Read raw IMU and battery-divider ADC values for bench diagnostics only.
    imu_values = None
    if imu is not None:
        try:
            imu_values = imu.read_raw()
        except Exception as exc:
            print("IMU read error:", exc)
            imu = None

    bat_raw = battery_adc.read_u16()
    # Approximation only; actual value depends on the Pico ADC reference and
    # the physical divider. Do not use this value as a flight safety cutoff.
    bat_voltage_est = (bat_raw / 65535.0) * 3.3 * 2.0

    # Status LED: solid when the remote link is fresh, blink otherwise.
    status_led.value(1 if not failsafe else ((now // 250) & 1))

    if last_remote_addr is not None and time.ticks_diff(now, last_telemetry_ms) >= 100:
        telemetry = {
            "v": 1,
            "seq": remote_command["seq"],
            "link_ms": packet_age,
            "failsafe": bool(failsafe),
            "local_arm": bool(local_arm_enabled),
            "arm_request": bool(arm_request),
            "motors_locked": True,
            "bat_adc": bat_raw,
            "bat_v_est": round(bat_voltage_est, 3),
            "imu": imu_values,
        }
        try:
            sock.sendto(ujson.dumps(telemetry).encode(), last_remote_addr)
        except OSError:
            pass
        last_telemetry_ms = now

    time.sleep_ms(2)
