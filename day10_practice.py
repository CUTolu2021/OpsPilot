from api_client import fetch_json 
query_params={
    "per_page":3,
    "sort":"updated"
}

request_headers={
    "Accept": "application/vnd.github+json",
    "User-Agent": "OpsPilot-Learning/0.1"
}
repositories = fetch_json("https://api.github.com/users/python/repos", query_params,request_headers)

print("Data type:", type(repositories))
print("Repositories returned:", len(repositories))
print()
print("Repository names:")
for repo in repositories:
    print("-", repo["name"] )