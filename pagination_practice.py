from api_client import fetch_json

def validate_repository_page(page_data):
    if isinstance(page_data, list):
        for data in page_data:
            if isinstance(data, dict):
                if "name" in data:
                    continue
                else:
                    raise ValueError("Key name does not exist")
            else:
                raise ValueError("Expected a dictionary")
    else:
        raise ValueError("Expected a list of repositories") 

from api_client import fetch_json

all_repositories = []
pagination_failed = False

for page in range(1, 3):
    query_params = {
        "per_page": 2,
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