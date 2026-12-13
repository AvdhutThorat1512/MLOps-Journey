import requests

def check_internet_api():
    url = "https://github.com"
    response = requests.get(url)

    if response.status_code == 200:
        print("Success! Connected to the server. Status Code:", response.status_code)
    else:
        print("Error! Something went wrong.")

if __name__ == "__main__":
    check_internet_api()
