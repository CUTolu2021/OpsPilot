from api_client import fetch_json
from validation import validate_repository_page 
def fetch_repository_pages(total_pages=2, per_page=2):
    all_repositories = []
    pagination_failed = False

    for page in range(1, total_pages + 1):
        query_params = {
                "per_page": per_page,
                "page": page,
                "sort": "full_name",
                "direction": "asc"
            }
        
        print(f"Fetching page {page}...")
    
        response = fetch_json(
            "https://api.github.com/users/python/repos",
            params=query_params
        )
    
        try:
            validate_repository_page(response)
    
        except ValueError as error:
            pagination_failed = True
            print("Validation failed:", error)
            break
    
        all_repositories.extend(response)
    return all_repositories, pagination_failed
    