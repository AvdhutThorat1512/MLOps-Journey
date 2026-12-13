import requests
from datetime import datetime

def check_api_health(url):
    try:
        response = requests.get(url, timeout=5)
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        if response.status_code == 200:
            data = response.json()
            print(f"[{current_time}] SUCCESS: Connected to {url}")
            print(f"Server Message: {data.get('current_user_url', 'API is working!')}")
        else:
            print(f"[{current_time}] WARNING: Status Code {response.status_code}")
            
    except Exception as e:
        print(f"CRITICAL ERROR: Failed to connect. Details: {e}")

if __name__ == "__main__":
    target_url = "https://github.com"
    check_api_health(target_url)
