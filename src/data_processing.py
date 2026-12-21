
import pandas as pd


def load_sensor_data():
    file_path = "data/sensor_data.csv"

    data = pd.read_csv(file_path)

    data["Timestamp"] = pd.to_datetime(data["Timestamp"])

    return data


def analyse_sensor_data(data):

    # Identify agricultural conditions
    data["Soil_Status"] = data["Soil_Moisture"].apply(
        lambda value: "Dry" if value < 30 else
        "Moist" if value < 60 else "Wet"
    )

    data["Temperature_Status"] = data["Temperature"].apply(
        lambda value: "High" if value > 35 else
        "Normal" if value >= 20 else "Low"
    )

    data["Humidity_Status"] = data["Humidity"].apply(
        lambda value: "Low" if value < 40 else "Normal"
    )

    data["Field_Status"] = data.apply(
        lambda row: "Needs Attention"
        if row["Soil_Moisture"] < 30
        or row["Temperature"] > 35
        or row["Humidity"] < 40
        else "Healthy",
        axis=1
    )

    return data


def generate_summary(data):

    print("\nAGRICULTURAL SENSOR ANALYSIS")
    print("=" * 55)

    print("\nAverage Sensor Readings:")

    print(f"Average Soil Moisture: {data['Soil_Moisture'].mean():.2f}%")
    print(f"Average Temperature: {data['Temperature'].mean():.2f} °C")
    print(f"Average Humidity: {data['Humidity'].mean():.2f}%")
    print(f"Average Light Intensity: {data['Light_Intensity'].mean():.2f} lux")

    print("\nField Condition Summary:")

    print(data["Field_Status"].value_counts())

    print("\nSoil Condition Summary:")

    print(data["Soil_Status"].value_counts())


def save_processed_data(data):

    output_path = "outputs/processed_sensor_data.csv"

    data.to_csv(output_path, index=False)

    print(f"\nProcessed data saved to: {output_path}")


if __name__ == "__main__":

    sensor_data = load_sensor_data()

    processed_data = analyse_sensor_data(sensor_data)

    generate_summary(processed_data)

    save_processed_data(processed_data)
