from src.report_generator import generate_report
from src.sensor_simulator import generate_sensor_data, save_sensor_data
from src.data_processing import (
    load_sensor_data,
    analyse_sensor_data,
    generate_summary,
    save_processed_data
)
from src.irrigation_control import (
    control_irrigation,
    generate_irrigation_logs
)
from src.analytics import generate_alerts


def main():

    print("\n" + "=" * 60)
    print(" IOT SMART AGRICULTURE MONITORING SYSTEM")
    print("=" * 60)

    print("\nSTEP 1: Generating sensor readings")

    sensor_data = generate_sensor_data(100)
    save_sensor_data(sensor_data)

    print("\nSTEP 2: Processing sensor data")

    data = load_sensor_data()
    processed = analyse_sensor_data(data)

    generate_summary(processed)
    save_processed_data(processed)

    print("\nSTEP 3: Automatic irrigation control")

    irrigation_data = control_irrigation(data.copy())
    generate_irrigation_logs(irrigation_data)

    print("\nSTEP 4: Agricultural alert generation")

    generate_alerts(data)
    print("\nSTEP 5: Generating agriculture report")
    generate_report()

    print("\n" + "=" * 60)
    print(" PROJECT EXECUTION COMPLETED SUCCESSFULLY")
    print("=" * 60)

    print("\nTo view the dashboard, run:")
    print("streamlit run app.py")


if __name__ == "__main__":
    main()
