# CraftDone – THT Quadcopter Project

## 1. Project Overview

CraftDone is a self-designed quadcopter project consisting of a drone and a matching remote controller. The goal is to create a compact, affordable and functional drone using mainly through-hole (THT) components.

Both the drone and the remote controller have their own custom-designed PCBs. The electronic circuits, PCB layouts and 3D models were created using KiCad and other design tools. The boards and their corresponding 3D-printed parts are designed to fit within a maximum size of 100 × 100 mm.

## 2. Drone

The drone's main control board is based on a Raspberry Pi Pico WH. It is responsible for processing sensor data and controlling the four motors.

The main components include:
- Raspberry Pi Pico WH as the main controller
- GY-521 module for measuring movement and orientation
- Four motor connections with MOSFETs and diodes
- Battery and power supply components
- Connectors for the motors and other modules

The design is intended to control all four motors independently. This is necessary to control the drone's movement and stability.

## 3. Remote Controller

The remote controller is designed to communicate with the drone and allow the user to control its movement.

Its main components include:
- Raspberry Pi Pico WH as the controller
- Two joystick modules for controlling the drone
- Multiplexer for reading the joystick signals
- 1S LiPo battery
- USB-C charging circuit
- Additional connectors and supporting components

The remote uses a single rechargeable LiPo battery instead of several disposable batteries. The USB-C charging circuit makes it possible to recharge the battery.

## 4. Circuit Design and PCB Layout

Both circuit diagrams and PCB layouts were designed in KiCad.

The components were arranged according to their functions to make the circuits easier to understand and the PCB layouts easier to assemble. Labels and power symbols were used in the schematics to keep the wiring clear and organised.

Footprints were assigned to the components to represent their real physical dimensions. A custom footprint library was also created and imported into KiCad.

The PCB layouts were designed with the component positions, connections and available space in mind. The boards are intended to be manufactured using standard PCB production services.

## 5. 3D Design and Enclosures

The mechanical parts of the project were designed to match the PCBs. The goal is to create suitable 3D-printed enclosures and mounting parts for the drone and remote controller.

3D models are used to check the component positions and fit of the design. The models can also be exported for use in other CAD programs, such as Fusion 360.

## 6. Bill of Materials (BOM) and Cost Planning

A detailed Bill of Materials was created for both PCBs. It contains the required components, quantities, product links and estimated prices.

To reduce the overall project cost, different online shops were compared. The prices of individual components were checked, and shipping costs, taxes and other additional fees were included in the calculations.

The cheapest suitable supplier was selected for each group of components. Since suitable motors and propellers were not available at the usual electronics shops, they were sourced separately from specialised suppliers.

The BOM also includes the estimated costs for PCB manufacturing and the additional materials needed for the project. The 3D-printed parts are made at home, so no external printing costs are included.

## 7. Project Goals

The main goals of CraftDone are:
- Designing a complete drone and remote controller from scratch
- Using mainly THT components
- Creating custom schematics and PCB layouts
- Designing suitable 3D-printed parts
- Keeping the boards and enclosures compact
- Finding affordable components and reducing overall costs
- Creating a design that can be assembled, tested and further improved

## 8. Current Development Status

The electronic circuits, PCB layouts, component selection and cost planning have been developed as part of this project.

The design still needs to be assembled and thoroughly tested. In particular, the motor control, communication between the drone and remote, power supply and flight stability must be checked before the drone can be considered flight-ready.

**Important:** The current design should be treated as a prototype. The drone must not be flown until the electronics, software, motor direction, propellers and safety functions have been tested successfully.

---

# 9. Project Screenshots
<img width="1789" height="895" alt="Screenshot 2026-12-26 120518" src="https://github.com/user-attachments/assets/73fcadcd-da02-409d-bab1-beb6b9ab8c2c" />
<img width="1787" height="711" alt="Screenshot 2026-12-28 141013" src="https://github.com/user-attachments/assets/4863cd2a-f2d0-43d8-85db-b182a3f5e556" />
<img width="1801" height="691" alt="Screenshot 2026-12-28 140944" src="https://github.com/user-attachments/assets/6e06b3d7-bb4a-4d4f-91ca-21e8b02d47c9" />
<img width="1733" height="1121" alt="Screenshot 2026-12-27 234620" src="https://github.com/user-attachments/assets/ef40be0b-de0c-4a85-82b7-7bef82d18868" />
<img width="1431" height="968" alt="Screenshot 2026-12-27 234211" src="https://github.com/user-attachments/assets/6e93e674-1998-401b-b2a9-38338018324f" />
<img width="1703" height="1067" alt="Screenshot 2026-12-27 233755" src="https://github.com/user-attachments/assets/1cabd222-3b3e-4665-a377-f45a990d34ee" />
<img width="1136" height="912" alt="Screenshot 2026-12-27 195214" src="https://github.com/user-attachments/assets/a0b9d818-1af6-4c64-bc45-e9b8a9701449" />
<img width="1722" height="1252" alt="Screenshot 2026-12-27 165101" src="https://github.com/user-attachments/assets/38e56e87-7a04-4ea9-a85b-e9c9765f015f" />
<img width="1792" height="1166" alt="Screenshot 2026-12-27 103531" src="https://github.com/user-attachments/assets/6af82c12-f2a0-413b-9c43-4dd20fbc9ef5" />
<img width="1886" height="881" alt="Screenshot 2026-12-27 103435" src="https://github.com/user-attachments/assets/958f43c2-807d-40e2-a34a-47cfe113592e" />
<img width="1160" height="849" alt="Screenshot 2026-12-26 190002" src="https://github.com/user-attachments/assets/5bb3e9dd-eaf5-4f35-b2a0-ebb520b42707" />
<img width="1385" height="805" alt="Screenshot 2026-12-26 120535" src="https://github.com/user-attachments/assets/277cd078-dcd1-4673-9dfa-aa83bce93648" />
<img width="1097" height="855" alt="remote PCB (1)" src="https://github.com/user-attachments/assets/99a7f150-b397-45be-b2a4-a954cd123e5c" />

