"""Run five representative goals and print the submission evidence."""
import json
from .agent import Agent
from tools.registry import tool_list

def main():
    agent = Agent(max_iterations=8, token_budget=8000)
    scenarios = [
        ("Summarise last month's sales by region and draft an email to the sales head",
         [("query_sales_db", {"report": "last_month_by_region"}),
          ("draft_email", {"to": "sales-head@example.com", "subject": "Last month's sales",
                           "body": "Please review the attached regional sales summary."})]),
        ("What is our leave policy and what is today's weather?",
         [("search_knowledge_base", {"query": "leave policy"}),
          ("fetch_live_data", {"latitude": 13.0827, "longitude": 80.2707})]),
        ("Prepare a regional sales report",
         [("query_sales_db", {"report": "total_by_region"}),
          ("generate_report", {"title": "Regional sales", "results": {"sales": {"regions": 3}}})]),
        ("Draft a CRM follow-up note",
         [("update_crm", {"customer_id": "CUST-1001", "field": "notes",
                          "value": "Follow up about the quarterly review."})]),
        ("Find annual leave allowance and prepare a report",
         [("search_knowledge_base", {"query": "annual leave"}),
          ("generate_report", {"title": "Leave policy findings",
                               "results": {"knowledge_base": {"matched": True}}})]),
    ]
    print("TOOL LIST (name | description | risk)")
    for item in tool_list():
        print(f"- {item['name']} | {item['description']} | {item['risk']}")
    print("\nSCENARIO RUNS")
    for index, (goal, plan) in enumerate(scenarios, 1):
        result = agent.run(goal, plan)
        print(json.dumps({"goal": f"Goal {index}: {goal}", "steps": len(result["steps"]),
                          "tokens": result["tokens"], "success": result["status"] == "success",
                          "status": result["status"]}, ensure_ascii=False))
    print("\nNote: weather call uses the public API; if offline, that scenario records a tool error.")

if __name__ == "__main__":
    main()
