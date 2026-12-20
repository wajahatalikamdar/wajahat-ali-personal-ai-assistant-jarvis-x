from jarvis_x.hardware import inspect, recommendation


def test_hardware_report_has_core_fields():
    report = inspect()
    assert {"os", "cpu", "cpu_count", "ram_gb", "free_disk_gb"} <= set(report)
    assert report["cpu_count"] and report["free_disk_gb"] >= 0


def test_recommendation_is_conservative_without_ram():
    assert "small" in recommendation({"ram_gb": None}).lower()
