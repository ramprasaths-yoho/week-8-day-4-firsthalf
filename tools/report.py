"""Summarise tool results."""
TOOL_DESCRIPTION = "Generate a concise report from supplied business-operation results."
JSON_SCHEMA = {
    "type": "object", "properties": {"title": {"type": "string", "maxLength": 200},
                                      "results": {"type": "object"}},
    "required": ["title", "results"], "additionalProperties": False
}
RISK_LEVEL = "low"
def generate_report(title: str, results: dict):
    if not isinstance(results, dict) or not isinstance(title, str) or not title.strip():
        raise ValueError("A title and results object are required.")
    return {"title": title, "summary": f"{title}: {len(results)} result section(s) included.",
            "sections": results}
