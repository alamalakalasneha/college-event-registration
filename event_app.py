EVENTS = {
    "Tech Fest": {"capacity": 2, "students": []}
}

def register_student(event_name, student_name):
    """Register a student if the event exists, has seats, and is not duplicated."""
    if event_name not in EVENTS:
        return "Event not found"

    event = EVENTS[event_name]
    if student_name in event["students"]:
        return "Already registered"
    if len(event["students"]) >= event["capacity"]:
        return "Event is full"

    event["students"].append(student_name)
    return "Registration successful"
