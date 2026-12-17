"""Small offline stand-in for the user's RAG knowledge-base pipeline."""
TOOL_DESCRIPTION = "Search the company knowledge base and return relevant policy snippets."
JSON_SCHEMA = {
    "type": "object", "properties": {"query": {"type": "string", "minLength": 1, "maxLength": 300}},
    "required": ["query"], "additionalProperties": False
}
RISK_LEVEL = "low"
DOCUMENTS = [
    "Annual leave policy: employees receive 18 days of annual leave.",
    "Leave requests should be submitted at least 5 working days in advance.",
    "Employees may carry over up to 3 unused leave days."
]
def search_knowledge_base(query: str):
    if not isinstance(query, str) or not query.strip() or len(query) > 300:
        raise ValueError("A valid knowledge-base query is required.")
    terms = set(query.lower().split())
    scored = [(sum(t in doc.lower() for t in terms), doc) for doc in DOCUMENTS]
    matches = [doc for score, doc in scored if score > 0]
    return {"query": query, "results": matches[:3], "source": "offline_demo_rag"}
