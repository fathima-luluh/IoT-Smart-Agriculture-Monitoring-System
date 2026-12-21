
import pandas as pd
from datetime import datetime


def generate_report():

    sensor = pd.read_csv("data/sensor_data.csv")
    processed = pd.read_csv("outputs/processed_sensor_data.csv")
    irrigation = pd.read_csv("outputs/irrigation_logs.csv")
    alerts = pd.read_csv("outputs/alerts.csv")

    report = []

    report.append("IOT SMART AGRICULTURE MONITORING SYSTEM")
    report.append("=" * 55)
    report.append(f"Report Generated: {datetime.now()}")
    report.append("")

    report.append("1. SENSOR DATA SUMMARY")
    report.append("-" * 40)
    report.append(f"Total Sensor Records: {len(sensor)}")
    report.append(
        f"Average Soil Moisture: {sensor['Soil_Moisture'].mean():.2f}%"
    )
    report.append(
        f"Average Temperature: {sensor['Temperature'].mean():.2f} C"
    )
    report.append(
        f"Average Humidity: {sensor['Humidity'].mean():.2f}%"
    )
    report.append(
        f"Average Light Intensity: {sensor['Light_Intensity'].mean():.2f} lux"
    )

    report.append("")
    report.append("2. FIELD CONDITION ANALYSIS")
    report.append("-" * 40)
    report.append(
        processed["Field_Status"].value_counts().to_string()
    )

    report.append("")
    report.append("3. IRRIGATION SUMMARY")
    report.append("-" * 40)
    report.append(
        irrigation["Irrigation_Status"].value_counts().to_string()
    )
    report.append(
        f"Total Estimated Water Usage: "
        f"{irrigation['Water_Usage_Liters'].sum():.2f} Liters"
    )

    report.append("")
    report.append("4. AGRICULTURAL ALERT SUMMARY")
    report.append("-" * 40)
    report.append(f"Total Alerts: {len(alerts)}")

    if not alerts.empty:
        report.append("\nAlert Categories:")
        report.append(alerts["Alert_Type"].value_counts().to_string())

        report.append("\nAlert Severity:")
        report.append(alerts["Severity"].value_counts().to_string())

    report.append("")
    report.append("5. PROJECT CONCLUSION")
    report.append("-" * 40)
    report.append(
        "The simulated IoT agriculture system successfully "
        "monitored environmental conditions, analysed sensor "
        "readings, generated irrigation decisions and detected "
        "agricultural risks."
    )

    report.append("")
    report.append("Note: All readings are simulated, not collected "
                  "from physical IoT hardware.")

    with open("reports/agriculture_report.txt", "w",
              encoding="utf-8") as file:
        file.write("\n".join(report))

    print("\nAgriculture report generated successfully!")
    print("Saved to: reports/agriculture_report.txt")


if __name__ == "__main__":
    generate_report()
