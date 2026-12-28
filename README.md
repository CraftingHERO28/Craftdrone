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

