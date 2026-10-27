import requests
import time

def simulate_request(attempt, fail_until=77):
    if attempt <= fail_until:
        response = requests.Response()
        response.status_code = 401
        response.headers["Retry-After"] = "1"

        raise requests.exceptions.HTTPError(
            "Simulated rate limit",
            response=response
        )

    return {"status": "success", "message": "Data retrieved"}

max_attempts = 3
for i in range (1, max_attempts + 1):
    try:
        res = simulate_request(i)
        if(res["status"] == "success"):
            print(f"Attempt {i} of {max_attempts}")
            print("Request successful!\nData retrieved")
        break
          
    except requests.exceptions.HTTPError as error:
        if (error.response.status_code == 429) and i < max_attempts:
            print(f"Attempt {i} of {max_attempts}")
            print(f"Rate limited. Waiting {error.response.headers["Retry-After"]} second...")
            time.sleep(int(error.response.headers["Retry-After"]))
        elif (error.response.status_code == 429) and i <= max_attempts:
            print(f"Attempt {i} of {max_attempts}")
            print("Rate limit encountered.")
            print()
            print("Maximum attempts reached.\nRequest failed.")
        else:
            print(f"Attempt {i} of {max_attempts}")
            print("Non 429 error occured with status code:", error.response.status_code)
            break
        print()

        