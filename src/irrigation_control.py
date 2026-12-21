
import pandas as pd


def control_irrigation(data):

    irrigation_status = []
    water_usage = []

    for moisture in data["Soil_Moisture"]:

        if moisture < 30:
            irrigation_status.append("ON")
            water_usage.append(2.0)

        elif moisture <= 60:
            irrigation_status.append("MONITOR")
            water_usage.append(0.0)

        else:
            irrigation_status.append("OFF")
            water_usage.append(0.0)

    data["Irrigation_Status"] = irrigation_status
    data["Water_Usage_Liters"] = water_usage

    return data


def generate_irrigation_logs(data):

    logs = data[
        ["Timestamp", "Soil_Moisture",
         "Irrigation_Status", "Water_Usage_Liters"]
    ].copy()

    logs.to_csv("outputs/irrigation_logs.csv", index=False)

    print("\nIRRIGATION CONTROL SUMMARY")
    print("=" * 45)

    print(logs["Irrigation_Status"].value_counts())

    print(
        "\nTotal estimated water usage:",
        logs["Water_Usage_Liters"].sum(),
        "liters"
    )

    print("\nIrrigation logs saved successfully!")


if __name__ == "__main__":

    data = pd.read_csv("data/sensor_data.csv")

    data = control_irrigation(data)

    generate_irrigation_logs(data)
