import requests
from api_client import fetch_json

urls = ["https://api.github.com/repos/python/cpython/ppp","https://api.github.com/users/python"]

for url in urls:
    try:
        repository = fetch_json(url)
        if(url == "https://api.github.com/repos/python/cpython" ):
            print("===== GITHUB REPOSITORY INFO =====\nRepository:", repository["full_name"],"\nDescription:", repository["description"],"\nStars:", repository["stargazers_count"],"\nOwner:", repository["owner"]["login"],"\n==================================")
        else:
            print()
            print("===== GITHUB ACCOUNT INFO =====\nAccount:", repository["login"],"\nPublic repositories:", repository["public_repos"],"\nFollowers:", repository["followers"],"\n==================================")

    except requests.exceptions.HTTPError as error:
        print("HTTP error status code:", error.response.status_code)
    except requests.exceptions.Timeout as error:
        print("Request timed out") 
    except requests.exceptions.ConnectionError as error:
        print("Connection failed")
    except requests.exceptions.RequestException:
        print("Network request failed")
