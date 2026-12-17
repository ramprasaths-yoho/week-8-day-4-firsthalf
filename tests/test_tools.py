import pytest
from tools.sales import query_sales_db, SQL_TEMPLATES
from tools.knowledge import search_knowledge_base
from tools.email import draft_email
from tools.crm import update_crm
from tools.report import generate_report
from tools.live_data import fetch_live_data
from tools.registry import TOOLS

def test_all_six_tools_registered():
    assert len(TOOLS) == 6
    assert all(x["description"] and x["schema"] and x["risk"] for x in TOOLS.values())

def test_sales_uses_fixed_template_and_filters():
    result = query_sales_db("total_by_region", "North")
    assert result["read_only"] is True
    assert [r["region"] for r in result["rows"]] == ["North"]

def test_sales_rejects_raw_sql():
    with pytest.raises(ValueError):
        query_sales_db("SELECT * FROM sales")

def test_sales_templates_are_application_owned():
    assert set(SQL_TEMPLATES) == {"last_month_by_region", "total_by_region"}
    assert all("SELECT" in sql for sql in SQL_TEMPLATES.values())

def test_knowledge_search():
    assert "18 days" in search_knowledge_base("annual leave")["results"][0]

def test_email_is_only_a_draft():
    assert draft_email("a@b.com", "Review", "Please review")["sent"] is False

def test_crm_is_mocked():
    assert update_crm("C1", "status", "warm")["persisted"] is False

def test_report_summary():
    assert generate_report("Sales", {"sales": []})["title"] == "Sales"

def test_live_data_injectable_fetcher():
    result = fetch_live_data(13.08, 80.27, fetcher=lambda url: {"current": {"temperature_2m": 30}})
    assert result["data"]["current"]["temperature_2m"] == 30

def test_live_data_rejects_bad_coordinates():
    with pytest.raises(ValueError):
        fetch_live_data(100, 0, fetcher=lambda url: {})
