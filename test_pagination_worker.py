from pagination_worker import fetch_repository_pages

def test_successful_pagination(monkeypatch):

    def fake_fetch(url, params=None):
        page = params["page"]

        if page == 1:
            return [
                {"name": "Repo A"},
                {"name": "Repo B"}
        ]
        elif page == 2:
            return [
                {"name": "Repo C"},
                {"name": "Repo D"}
            ]
    monkeypatch.setattr(
    "pagination_worker.fetch_json",
    fake_fetch
)
    repositories, failed = fetch_repository_pages(
    total_pages=2,
    per_page=2
)
    assert repositories[0]["name"] == "Repo A"
    assert repositories[3]["name"] == "Repo D"
    assert failed == False

def test_pagination_stops_on_invalid_page(monkeypatch):
    requested_pages = []

    def fake_fetch(url, params=None):
        page = params["page"]
        requested_pages.append(page)
        if page == 1:
            return [
                {"name": "Repo A"},
                {"name": "Repo B"}
        ]
        elif page == 2:
            return {"Error": "No data"}
        
    monkeypatch.setattr(
        "pagination_worker.fetch_json",
        fake_fetch)
    repositories, failed = fetch_repository_pages(
        total_pages=3,
        per_page=2
    )
    assert len(requested_pages) == 2
    assert requested_pages[0] == 1
    assert requested_pages[1] == 2
    assert failed == True
        
            
