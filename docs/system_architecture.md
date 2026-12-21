# System Architecture



## 1. Overview



The IoT Smart Agriculture Monitoring System is a Python-based simulation that monitors agricultural environmental conditions and makes rule-based irrigation decisions.



## 2. Architecture Flow



```text

Sensor Simulator

&#x20;     |

&#x20;     v

Sensor Data CSV

&#x20;     |

&#x20;     v

Data Processing Module

&#x20;     |

&#x20;     v

Agricultural Condition Analysis

&#x20;     |

&#x20;     +--------------------+

&#x20;     |                    |

&#x20;     v                    v

Irrigation Control     Alert Generation

&#x20;     |                    |

&#x20;     v                    v

Irrigation Logs        Alert Logs

&#x20;     |                    |

&#x20;     +---------+----------+

&#x20;               |

&#x20;               v

&#x20;      Streamlit Dashboard

&#x20;               |

&#x20;               v

&#x20;       Agriculture Report

```



## 3. Module Responsibilities



| Module | Responsibility |

|---|---|

| sensor\_simulator.py | Generates simulated sensor readings |

| data\_processing.py | Processes and classifies sensor data |

| irrigation\_control.py | Determines irrigation status |

| analytics.py | Generates agricultural alerts |

| report\_generator.py | Produces the text report |

| app.py | Displays the monitoring dashboard |

| main.py | Executes the complete processing pipeline |



## 4. Sensor Parameters



- Soil moisture: Percentage

- Temperature: Degrees Celsius

- Humidity: Percentage

- Light intensity: Lux



## 5. Irrigation Logic



- Below 30% soil moisture: irrigation ON.

- From 30% to 60%: monitor.

- Above 60%: irrigation OFF.



## 6. Future Hardware Architecture



A future implementation can connect ESP32 hardware and physical sensors through MQTT communication.



```text

Physical Sensors

&#x20;     |

&#x20;     v

ESP32 Microcontroller

&#x20;     |

&#x20;     v

MQTT Broker

&#x20;     |

&#x20;     v

Python Processing Application

&#x20;     |

&#x20;     v

Database and Dashboard

```



\*\*Current implementation:\*\* Python simulation with CSV storage. No physical sensors or live MQTT communication are currently implemented.


