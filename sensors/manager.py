from event_states import latest_sensor_data, sensor_lock


def update_sensor_data(data):
    with sensor_lock:
        latest_sensor_data.update(data)


def get_sensor_data():
    with sensor_lock:
        return latest_sensor_data.copy()
