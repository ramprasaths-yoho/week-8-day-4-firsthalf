"""Mock email drafting; no email is sent."""
TOOL_DESCRIPTION = "Create a draft email for review; never send it."
JSON_SCHEMA = {
    "type": "object",
    "properties": {"to": {"type": "string", "maxLength": 200},
                   "subject": {"type": "string", "maxLength": 200},
                   "body": {"type": "string", "maxLength": 5000}},
    "required": ["to", "subject", "body"], "additionalProperties": False
}
RISK_LEVEL = "medium"
def draft_email(to: str, subject: str, body: str):
    if not all(isinstance(x, str) and x.strip() for x in (to, subject, body)):
        raise ValueError("Recipient, subject and body are required.")
    return {"status": "draft_created", "to": to, "subject": subject,
            "body": body, "sent": False}
