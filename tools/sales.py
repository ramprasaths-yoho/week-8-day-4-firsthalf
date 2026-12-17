"""Read-only sales reporting using fixed SQL templates."""
from datetime import date

TOOL_DESCRIPTION = "Return a sales summary using an allow-listed report and optional region."
JSON_SCHEMA = {
    "type": "object",
    "properties": {
        "report": {"type": "string", "enum": ["last_month_by_region", "total_by_region"]},
        "region": {"type": "string", "maxLength": 80}
    },
    "required": ["report"], "additionalProperties": False
}
RISK_LEVEL = "low"

# SQL is application-owned. Callers can select a template, never submit SQL.
SQL_TEMPLATES = {
    "last_month_by_region": """
        SELECT region, SUM(amount) AS total_sales
        FROM sales
        WHERE sale_date >= %s AND sale_date < %s
        GROUP BY region ORDER BY region
    """,
    "total_by_region": """
        SELECT region, SUM(amount) AS total_sales
        FROM sales
        GROUP BY region ORDER BY region
    """
}

class DemoSalesDB:
    """Offline deterministic adapter used by the demo and unit tests."""
    rows = [
        {"region": "North", "total_sales": 125000.0},
        {"region": "South", "total_sales": 98000.0},
        {"region": "West", "total_sales": 112500.0},
    ]
    def execute_template(self, template, params=()):
        return [dict(row) for row in self.rows]

def query_sales_db(report: str, region: str = "", db=None):
    if report not in SQL_TEMPLATES:
        raise ValueError("Unknown report. Choose an allow-listed report.")
    if not isinstance(region, str) or len(region) > 80:
        raise ValueError("Invalid region.")
    # The demo adapter follows the same fixed-template boundary.
    adapter = db or DemoSalesDB()
    params = ()
    if report == "last_month_by_region":
        today = date.today()
        first_this_month = date(today.year, today.month, 1)
        last_month_end = first_this_month
        last_month_start = date(today.year - (today.month == 1),
                                12 if today.month == 1 else today.month - 1, 1)
        params = (last_month_start, last_month_end)
    rows = adapter.execute_template(SQL_TEMPLATES[report], params)
    if region:
        rows = [r for r in rows if r.get("region", "").lower() == region.lower()]
    return {"report": report, "rows": rows, "read_only": True}
