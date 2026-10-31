from api_client import fetch_json
from validation import validate_repository_page
from pagination_worker import fetch_repository_pages

all_repositories, pagination_failed = fetch_repository_pages(total_pages=2, per_page=2)

if pagination_failed:
    print()
    print("Pagination failed!")
    print("Valid records collected:", len(all_repositories))
    print("Results are incomplete.")

else:
    print()
    print("Pagination successful!")
    print("Total repositories retrieved:", len(all_repositories))
    print()

    print("Repository names:")
    for repo in all_repositories:
        print("-", repo["name"])