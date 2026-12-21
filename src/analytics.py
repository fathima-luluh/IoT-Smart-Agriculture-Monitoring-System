
import pandas as pd


def generate_alerts(data):

    alerts = []

    for _, row in data.iterrows():

        timestamp = row["Timestamp"]

        if row["Soil_Moisture"] < 30:
            alerts.append({
                "Timestamp": timestamp,
                "Alert_Type": "LOW SOIL MOISTURE",
                "Reading": row["Soil_Moisture"],
                "Message": "Soil is dry. Irrigation recommended.",
                "Severity": "HIGH"
            })

        if row["Temperature"] > 35:
            alerts.append({
                "Timestamp": timestamp,
                "Alert_Type": "HIGH TEMPERATURE",
                "Reading": row["Temperature"],
                "Message": "Temperature is too high.",
                "Severity": "HIGH"
            })

        if row["Humidity"] < 40:
            alerts.append({
                "Timestamp": timestamp,
                "Alert_Type": "LOW HUMIDITY",
                "Reading": row["Humidity"],
                "Message": "Humidity is below the normal range.",
                "Severity": "MEDIUM"
            })

    alert_data = pd.DataFrame(alerts)

    if alert_data.empty:
        alert_data = pd.DataFrame(columns=[
            "Timestamp", "Alert_Type", "Reading",
            "Message", "Severity"
        ])

    alert_data.to_csv("outputs/alerts.csv", index=False)

    print("\nAGRICULTURAL ALERT REPORT")
    print("=" * 50)

    print(f"Total alerts generated: {len(alert_data)}")

    if not alert_data.empty:
        print("\nAlert categories:")
        print(alert_data["Alert_Type"].value_counts())

        print("\nSeverity summary:")
        print(alert_data["Severity"].value_counts())

        print("\nRecent alerts:")
        print(alert_data.head(10).to_string(index=False))

    print("\nAlerts saved to outputs/alerts.csv")


if __name__ == "__main__":

    data = pd.read_csv("data/sensor_data.csv")

    generate_alerts(data)
