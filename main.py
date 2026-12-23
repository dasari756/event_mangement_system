
from fastapi import FastAPI, Query, Body

app = FastAPI(title="Event Ticket Management System")

# Temporary event database
events = {
    1: {
        "id": 1,
        "event_name": "Python Conference",
        "event_category": "Conference",
        "organizer_name": "Tech Events",
        "venue": "HICC",
        "city": "Hyderabad",
        "event_date": "2026-12-28",
        "event_time": "10:00 AM",
        "ticket_price": 999,
        "total_tickets": 500,
        "available_tickets": 350,
        "event_status": "Upcoming"
    },

    2: {
        "id": 2,
        "event_name": "Music Night",
        "event_category": "Concert",
        "organizer_name": "Music Events",
        "venue": "Open Grounds",
        "city": "Bengaluru",
        "event_date": "2027-01-09",
        "event_time": "06:30 PM",
        "ticket_price": 1499,
        "total_tickets": 1000,
        "available_tickets": 620,
        "event_status": "Upcoming"
    },

    3: {
        "id": 3,
        "event_name": "Data Workshop",
        "event_category": "Workshop",
        "organizer_name": "Learn Hub",
        "venue": "City Hall",
        "city": "Pune",
        "event_date": "2026-11-14",
        "event_time": "09:30 AM",
        "ticket_price": 499,
        "total_tickets": 60,
        "available_tickets": 0,
        "event_status": "Completed"
    }
}


# Validate event data
def validate_event(event):
    required_fields = [
        "event_name",
        "event_category",
        "organizer_name",
        "venue",
        "city",
        "event_date",
        "event_time",
        "ticket_price",
        "total_tickets",
        "available_tickets",
        "event_status"
    ]

    for field in required_fields:
        if field not in event:
            return f"Missing field: {field}"

    if event["ticket_price"] < 0:
        return "Ticket price cannot be negative"

    if event["total_tickets"] < 0 or event["available_tickets"] < 0:
        return "Ticket counts cannot be negative"

    if event["available_tickets"] > event["total_tickets"]:
        return "Available tickets cannot exceed total tickets"

    return None


# GET - Home
@app.get("/")
def home():
    return {"message": "Welcome to Event Ticket Management API"}


# GET - View all events
@app.get("/events")
def get_events():
    return list(events.values())


# GET - Filter events
@app.get("/events/filter")
def filter_events(
    event_name: str = Query(None),
    event_category: str = Query(None),
    city: str = Query(None),
    event_status: str = Query(None)
):
    result = []

    for event in events.values():

        if event_name and event_name.lower() not in event["event_name"].lower():
            continue

        if event_category and event_category.lower() != event["event_category"].lower():
            continue

        if city and city.lower() != event["city"].lower():
            continue

        if event_status and event_status.lower() != event["event_status"].lower():
            continue

        result.append(event)

    return result


# GET - View one event
@app.get("/events/{event_id}")
def get_event(event_id: int):

    if event_id in events:
        return events[event_id]

    return {"message": "Event not found"}


# POST - Add a new event
@app.post("/events")
def add_event(event: dict = Body(...)):

    error = validate_event(event)

    if error:
        return {"message": error}

    if events:
        event_id = max(events.keys()) + 1
    else:
        event_id = 1

    new_event = event.copy()
    new_event["id"] = event_id

    events[event_id] = new_event

    return {
        "message": "Event added successfully",
        "event_id": event_id,
        "event": new_event
    }


# PUT - Update event
@app.put("/events/{event_id}")
def update_event(event_id: int, event: dict = Body(...)):

    if event_id not in events:
        return {"message": "Event not found"}

    error = validate_event(event)

    if error:
        return {"message": error}

    updated_event = event.copy()
    updated_event["id"] = event_id

    events[event_id] = updated_event

    return {
        "message": "Event updated successfully",
        "event": updated_event
    }


# DELETE - Delete event
@app.delete("/events/{event_id}")
def delete_event(event_id: int):

    if event_id not in events:
        return {"message": "Event not found"}

    del events[event_id]

    return {
        "message": "Event deleted successfully",
        "event_id": event_id
    }
