# 🌱 IoT Smart Agriculture Monitoring System



A Python-based simulated IoT agriculture monitoring system that analyses environmental sensor readings, monitors field conditions, automates irrigation decisions, and generates agricultural alerts through an interactive Streamlit dashboard.



## Project Overview



This project demonstrates how IoT concepts can support smart agriculture by monitoring:



- Soil moisture

- Temperature

- Humidity

- Light intensity



The system generates simulated sensor readings, processes agricultural data, identifies potentially unhealthy conditions, recommends irrigation actions, and produces analytical reports.



\*\*Note:\*\* This version uses simulated sensor data. Physical IoT hardware is not required.



## Features



- Simulated agricultural IoT sensor readings.

- Automated sensor data processing using Pandas and NumPy.

- Soil condition classification.

- Agricultural field health analysis.

- Rule-based automatic irrigation decisions.

- Water usage estimation.

- Agricultural risk and alert detection.

- Interactive Streamlit dashboard.

- Sensor monitoring charts.

- Automated text report generation.

- CSV-based data storage.



## Technology Stack



| Technology | Purpose |

|---|---|

| Python | Core programming |

| Pandas | Data processing |

| NumPy | Numerical operations |

| Matplotlib | Sensor visualizations |

| Seaborn | Data visualization library |

| Streamlit | Interactive dashboard |

| CSV | Sensor and output storage |

| Paho-MQTT | Future MQTT integration |



## Project Architecture



```text

Sensor Simulation

&#x20;      |

&#x20;      v

Sensor Data CSV

&#x20;      |

&#x20;      v

Data Processing

&#x20;      |

&#x20;      v

Agricultural Condition Analysis

&#x20;      |

&#x20;      +------------------+

&#x20;      |                  |

&#x20;      v                  v

Irrigation Control    Alert Generation

&#x20;      |                  |

&#x20;      v                  v

Irrigation Logs       Alert Logs

&#x20;      |                  |

&#x20;      +---------+--------+

&#x20;                |

&#x20;                v

&#x20;         Streamlit Dashboard

&#x20;                |

&#x20;                v

&#x20;         Agriculture Report

```



## Project Structure



```text

IoT-Smart-Agriculture-Monitoring-System/

|

|-- data/

|   |-- sensor\_data.csv

|

|-- src/

|   |-- sensor\_simulator.py

|   |-- data\_processing.py

|   |-- irrigation\_control.py

|   |-- mqtt\_handler.py

|   |-- analytics.py

|   |-- report\_generator.py

|

|-- outputs/

|   |-- processed\_sensor\_data.csv

|   |-- irrigation\_logs.csv

|   |-- alerts.csv

|

|-- reports/

|   |-- agriculture\_report.txt

|

|-- images/

|-- docs/

|

|-- main.py

|-- app.py

|-- requirements.txt

|-- README.md

|-- .gitignore

```



## Installation



### 1. Clone the repository



```bash

git clone https://github.com/YOUR\_USERNAME/IoT-Smart-Agriculture-Monitoring-System.git

cd IoT-Smart-Agriculture-Monitoring-System

```



### 2. Create a virtual environment



```bash

python -m venv venv

```



### 3. Activate the environment



Windows PowerShell:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



### 4. Install dependencies



```bash

pip install -r requirements.txt

```



## Running the Project



### Generate sensor data and run the complete pipeline



```bash

python main.py

```



### Launch the dashboard



```bash

streamlit run app.py

```



### Generate the agriculture report



```bash

python src/report\_generator.py

```



## Irrigation Decision Rules



| Soil Moisture | Decision |

|---|---|

| Below 30% | Irrigation ON |

| 30% to 60% | Monitor |

| Above 60% | Irrigation OFF |



These are demonstration thresholds and should be calibrated for a real crop, soil type, and sensor setup.



## Sample Project Results



The current simulated dataset produced:



| Metric | Result |

|---|---:|

| Sensor records | 100 |

| Healthy readings | 50 |

| Readings needing attention | 50 |

| Irrigation ON decisions | 29 |

| Irrigation OFF decisions | 32 |

| Monitor decisions | 39 |

| Estimated water usage | 58 litres |

| Agricultural alerts | 65 |



## Future Enhancements



- ESP32 and physical sensor integration.

- Real-time MQTT communication.

- SQLite database integration.

- Crop-specific irrigation thresholds.

- Weather API integration.

- Email or mobile notifications.

- More advanced predictive analytics.

- Deployment to a cloud platform.



## Skills Demonstrated



- Python programming

- IoT system simulation

- Data analysis and processing

- Rule-based automation

- Data visualization

- Dashboard development

- Report generation

- Modular software development

- Git and GitHub



## Disclaimer



This is an educational simulation project. Sensor readings and irrigation decisions are simulated and should not be used as direct instructions for real agricultural operations.



## Author



\*\*Student Project — IoT Smart Agriculture Monitoring System\*\*



## Project Screenshots

### 1. Streamlit Dashboard
![Agriculture Monitoring Dashboard](screenshots/dashboard.png)

### 2. Main Program Execution
![Main Execution](screenshots/main_execution.png)

### 3. Sensor Dataset
![Sensor Dataset](screenshots/sensor_dataset.png)

### 4. Agriculture Analysis Report
![Agriculture Report](screenshots/agriculture_report.png)

