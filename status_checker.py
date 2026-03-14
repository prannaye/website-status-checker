import requests

url = input("Enter a website URL (example: https://google.com): ")

try:
    response = requests.get(url)

    print("Status Code:", response.status_code)

    if response.status_code == 200:
        print("Website is reachable.")
    else:
        print("Website responded but returned a different status.")

except requests.exceptions.RequestException:
    print("Could not connect to the website.")