from datetime import datetime


def normalize_reference_field(field):
    """
    Convert ServiceNow reference object to its value
    """
    if isinstance(field, dict):
        return field.get("value")
    return field


def parse_datetime(value):
    """
    Convert ServiceNow datetime string to Python datetime
    """
    if not value:
        return None

    try:
        return datetime.strptime(value, "%Y-%m-%d %H:%M:%S")
    except Exception:
        return None


def normalize_incident(record: dict):

    return {
        "number": record.get("number"),
        "short_description": record.get("short_description"),
        "description": record.get("description"),
        "category": record.get("category"),
        "priority": int(record.get("priority")) if record.get("priority") else None,
        "cmdb_ci": normalize_reference_field(record.get("cmdb_ci")),
        "state": record.get("state"),

        # timestamps
        "opened_at": parse_datetime(record.get("opened_at")),
        "resolved_at": parse_datetime(record.get("resolved_at")),
        "sys_updated_on": parse_datetime(record.get("sys_updated_on")),
    }