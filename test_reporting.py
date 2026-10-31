from reporting import count_incident_statuses


def test_count_incident_statuses():
    incident = [
        {
            "severity": "High",
            "resolved": False,
        },
        {
            "severity": "Medium",
            "resolved": False,
        },
        {
            "severity": "High",
            "resolved": True,
        },
    ]
    result1, result2 = count_incident_statuses(incident)
    assert result1 == 2
    assert result2 == 1


def test_all_incidents_resolved():
    incident = [
        {
            "severity": "High",
            "resolved": True,
        },
        {
            "severity": "Medium",
            "resolved": True,
        },
    ]
    result1, result2 = count_incident_statuses(incident)
    assert result1 == 0
    assert result2 == 0
