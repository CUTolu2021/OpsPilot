import requests


try:
    response = requests.get("https://api.github.com/repos/python/cpython", timeout=10)
    
    if response.status_code == 200:
        repository = response.json()
        print("HTTP Status:", response.status_code)
        print("API request successful")
        print()
        print("===== GITHUB REPOSITORY INFO =====\nRepository:", repository["full_name"],"\nDescription:", repository["description"],"\nStars:", repository["stargazers_count"],"\nOwner:", repository["owner"]["login"],"\n==================================")
    else:
        print("API request failed")
except requests.exceptions.RequestException:
    print("Network request failed")
