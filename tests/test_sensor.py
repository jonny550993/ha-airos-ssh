from types import SimpleNamespace

from custom_components.airos_xs2_ssh.sensor import AiRXS2Sensor


def test_long_sensor_state_is_kept_in_attributes():
    details = "route information\n" * 100

    sensor = object.__new__(AiRXS2Sensor)
    sensor.coordinator = SimpleNamespace(data={"routing_table": details})
    sensor.key = "routing_table"
    sensor._static_value = None

    assert len(sensor.native_value) <= 255
    assert sensor.native_value.startswith("Full data in attributes")
    assert sensor.extra_state_attributes == {"details": details}


def test_short_sensor_state_is_unchanged():
    sensor = object.__new__(AiRXS2Sensor)
    sensor.coordinator = SimpleNamespace(data={"hostname": "nanostation"})
    sensor.key = "hostname"
    sensor._static_value = None

    assert sensor.native_value == "nanostation"
    assert sensor.extra_state_attributes is None
