import event_app


def test_register_student_success():
    event_app.EVENTS["Test Event"] = {
        "capacity": 2,
        "students": []
    }

    result = event_app.register_student(
        "Test Event", "Anu"
    )

    assert result == "Registration successful"
    assert "Anu" in event_app.EVENTS["Test Event"]["students"]
