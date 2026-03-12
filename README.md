# MATE ROV Control Interface (PyQt5)

This repository contains the graphical control interface developed for our **MATE ROV competition robot**.  
The system integrates a **PyQt5 graphical user interface with joystick input using pygame** to provide real-time feedback and control signals for an underwater remotely operated vehicle (ROV).

The interface allows the operator to monitor movement states, toggle onboard components such as LEDs and the gripper, and visualize directional commands derived from joystick input.

## Project Overview

The goal of this project was to develop a **desktop-based control interface for an ROV** that could be used during the MATE ROV competition.

The interface performs the following tasks:

- Reads joystick inputs using the `pygame` library
- Converts joystick axis values into directional states
- Displays movement states (forward, backward, up, down, etc.)
- Displays rotation commands
- Shows actuator states such as:
  - Gripper
  - LED
  - Leakage sensor
- Updates the GUI in real time

The GUI was implemented using **PyQt5** to provide a responsive and visually structured control panel for the ROV operator.



## Repository Structure

```
MATE_ROV_Control_Interface
├── README.md
├── requirements.txt
├── src
│   └── rov_gui_controller.py
│
├── competition_specifications
│   ├── 2023_EXPLORER_Manual_FINAL_1_17_2023_withcover.pdf
│   └── 2023_MATE_ROV_Competition_Briefing_5.pdf
│
├── development_history
│   ├── joystick_only
│   │   └── joystick_interface.py
│   └── pyqt_iterations
│       ├── joystick_gui_combined_code4.py
│       └── rovfinalfinalfinal2.py
│
└── media
    └── rov_gui_demo.gif
```

## Installation

Clone the repository:

```
git clone https://github.com/Noah-Yohannes/MATE-ROV-control-interface.git
cd mate-rov-control-interface
```

Install the required dependencies:

```
pip install -r requirements.txt
```

## Running the Interface

Navigate to the source directory and run:

```
python src/rov_gui_controller.py
```

Ensure that a compatible joystick is connected before launching the application.

## How the System Works

### 1. Joystick Input

Joystick data is captured using the **pygame joystick module**.  
Axis values from the controller are continuously read and mapped to directional motion states.

Example axes used:

- X-axis → lateral movement
- Y-axis → forward/backward movement
- Z-axis → rotational movement
- Turbo axis → vertical movement

### 2. Motion State Mapping

Raw joystick axis values are mapped into discrete motion states:

| Axis Value Range | Motion State |
|------------------|-------------|
| Small deviation | Low |
| Medium deviation | Medium |
| Large deviation | High |

These states are displayed on the GUI in real time.

### 3. GUI Interface

The PyQt5 GUI displays:

- Directional movement
- Rotation commands
- Vertical motion
- Actuator states

The interface also displays status indicators for:

- Gripper
- LED
- Leakage sensor

### 4. Real-Time GUI Updates

The system continuously reads joystick input and updates GUI labels accordingly to reflect the current control state.

## Development History

During development several interface prototypes were implemented before arriving at the final PyQt5-based interface.

### Tkinter Prototype

An early version of the interface was implemented using Tkinter before migrating to PyQt5 for improved flexibility.

### Joystick Interface

A standalone joystick testing script was used to verify controller input before integrating it into the GUI.

### PyQt Iterations

Multiple PyQt interface iterations were tested while refining the control logic and display layout.

These scripts are preserved in the `development_history` directory.

## Competition Specifications

Official competition documents used during development are included in the `competition_specifications` directory.

These documents define the technical constraints and mission requirements for the MATE ROV competition.

## Python libraries Used

- Python
- PyQt5
- pygame
- screeninfo

## Future Improvements

Possible improvements to the system include:

- Serial communication with onboard microcontrollers
- Video stream integration from ROV cameras
- Telemetry display (depth, temperature, battery)
- Mission automation support

## License

This project is provided for educational and research purposes.
