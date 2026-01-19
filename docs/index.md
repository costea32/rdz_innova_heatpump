---
layout: default
title: Home
nav_order: 1
---

# RDZ PDC Heat Pump Monitor

A custom Home Assistant integration for monitoring and controlling RDZ PDC heat pumps via their embedded web interface.

![Heat Pump Dashboard Overview](assets/images/dashboard-overview.png)
*Dashboard overview showing heat pump status and controls*

## Features

- **Climate Control** - Thermostat entity for controlling heating/cooling water temperature
- **Water Heater Control** - Dedicated entity for domestic hot water (DHW) temperature control
- **Comprehensive Monitoring** - 12+ sensors for temperatures, setpoints, and runtime statistics
- **Status Indicators** - 10 binary sensors for operational states
- **Local Polling** - Direct communication with heat pump, no cloud dependency
- **Dashboard Included** - Pre-configured Lovelace dashboard YAML

## Supported Data Points

### Temperature Sensors

| Sensor | Description |
|--------|-------------|
| Inlet Setpoint (ISP) | Smart heating setpoint temperature |
| System Setpoint (SSP) | System setpoint temperature |
| Water T1 | Inflow/supply water temperature |
| Water T2 | Outflow/return water temperature |
| DHW T3 | Domestic hot water temperature |
| Outdoor T4 | External/outdoor temperature |
| Water Setpoint | Target heating water temperature |
| DHW Setpoint | Target domestic hot water temperature |

### Status Sensors

| Sensor | Description |
|--------|-------------|
| Heating | Heat pump is in heating mode |
| Cooling | Heat pump is in cooling mode |
| Working | Compressor is running |
| DHW Mode | Domestic hot water heating active |
| Water Pump | Circulation pump is active |
| Auxiliary Heater | Backup electric heater running |
| Standby | System in standby mode |
| Alarm | System alarm active |

### Runtime Statistics

| Sensor | Description |
|--------|-------------|
| Runtime (PDC) | Total compressor operating hours |
| Auxiliary Heater Runtime | Total backup heater operating hours |

## Quick Links

- [Installation Guide](installation.md)
- [Configuration](configuration.md)
- [Dashboard Setup](dashboard.md)
- [Troubleshooting](troubleshooting.md)
- [API Reference](api.md)

## Requirements

- Home Assistant 2023.1 or newer
- RDZ PDC heat pump with web interface
- Network access to heat pump from Home Assistant

## License

This project is provided as-is for personal use with RDZ PDC heat pumps.
