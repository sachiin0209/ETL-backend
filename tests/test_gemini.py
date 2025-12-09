from ingestion.api_source import fetch_from_api

def test_gemini_api():
    rec = fetch_from_api()
    assert "text" in rec
