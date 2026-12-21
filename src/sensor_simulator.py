
import pandas as pd
import numpy as np
from datetime import datetime, timedelta


def generate_sensor_data(num_records=100, seed=42):
    """
    Generate simulated agricultural IoT sensor readings.
    """

    np.random.seed(seed)

    start_time = datetime.now()

    timestamps = [
        start_time + timedelta(minutes=15 * i)
        for i in range(num_records)
    ]

    soil_moisture = np.random.uniform(15, 85, num_records)
    temperature = np.random.uniform(20, 40, num_records)
    humidity = np.random.uniform(35, 90, num_records)
    light_intensity = np.random.uniform(1000, 10000, num_records)

    data = pd.DataFrame({
        "Timestamp": timestamps,
        "Soil_Moisture": soil_moisture.round(2),
        "Temperature": temperature.round(2),
        "Humidity": humidity.round(2),
        "Light_Intensity": light_intensity.round(2)
    })

    return data


def save_sensor_data(data):
    output_path = "data/sensor_data.csv"
    data.to_csv(output_path, index=False)

    print("\nSensor data successfully generated!")
    print(f"Total records: {len(data)}")
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    sensor_data = generate_sensor_data(num_records=100)

    print("\nSAMPLE SENSOR READINGS")
    print("=" * 60)
    print(sensor_data.head(10).to_string(index=False))

    save_sensor_data(sensor_data)
