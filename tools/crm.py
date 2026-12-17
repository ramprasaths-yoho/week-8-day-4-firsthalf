"""Mock CRM update; no external CRM is modified."""
TOOL_DESCRIPTION = "Prepare a simulated CRM record update for confirmation."
JSON_SCHEMA = {
    "type": "object",
    "properties": {"customer_id": {"type": "string", "maxLength": 80},
                   "field": {"type": "string", "enum": ["status", "notes", "owner"]},
                   "value": {"type": "string", "maxLength": 500}},
    "required": ["customer_id", "field", "value"], "additionalProperties": False
}
RISK_LEVEL = "high"
def update_crm(customer_id: str, field: str, value: str):
    if not customer_id.strip() or field not in {"status", "notes", "owner"} or len(value) > 500:
        raise ValueError("Invalid CRM update.")
    return {"status": "simulated", "customer_id": customer_id,
            "field": field, "value": value, "persisted": False}
