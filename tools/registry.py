"""Tool registry with descriptions, JSON schemas and risk labels."""
from .sales import query_sales_db, TOOL_DESCRIPTION as SALES_DESC, JSON_SCHEMA as SALES_SCHEMA, RISK_LEVEL as SALES_RISK
from .knowledge import search_knowledge_base, TOOL_DESCRIPTION as KB_DESC, JSON_SCHEMA as KB_SCHEMA, RISK_LEVEL as KB_RISK
from .email import draft_email, TOOL_DESCRIPTION as EMAIL_DESC, JSON_SCHEMA as EMAIL_SCHEMA, RISK_LEVEL as EMAIL_RISK
from .crm import update_crm, TOOL_DESCRIPTION as CRM_DESC, JSON_SCHEMA as CRM_SCHEMA, RISK_LEVEL as CRM_RISK
from .report import generate_report, TOOL_DESCRIPTION as REPORT_DESC, JSON_SCHEMA as REPORT_SCHEMA, RISK_LEVEL as REPORT_RISK
from .live_data import fetch_live_data, TOOL_DESCRIPTION as LIVE_DESC, JSON_SCHEMA as LIVE_SCHEMA, RISK_LEVEL as LIVE_RISK

TOOLS = {
    "query_sales_db": {"function": query_sales_db, "description": SALES_DESC, "schema": SALES_SCHEMA, "risk": SALES_RISK},
    "search_knowledge_base": {"function": search_knowledge_base, "description": KB_DESC, "schema": KB_SCHEMA, "risk": KB_RISK},
    "draft_email": {"function": draft_email, "description": EMAIL_DESC, "schema": EMAIL_SCHEMA, "risk": EMAIL_RISK},
    "update_crm": {"function": update_crm, "description": CRM_DESC, "schema": CRM_SCHEMA, "risk": CRM_RISK},
    "generate_report": {"function": generate_report, "description": REPORT_DESC, "schema": REPORT_SCHEMA, "risk": REPORT_RISK},
    "fetch_live_data": {"function": fetch_live_data, "description": LIVE_DESC, "schema": LIVE_SCHEMA, "risk": LIVE_RISK},
}
def tool_list():
    return [{"name": name, "description": item["description"], "risk": item["risk"]}
            for name, item in TOOLS.items()]
