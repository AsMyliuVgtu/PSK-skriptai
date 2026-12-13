import requests

URL = "http://127.0.0.1:5000/v1/chat/completions"
limits = [10, 50, 100]
requests_per_limit = 5

for limit in limits:
    print(f"\nTestuojamas limitas: {limit} tokenų")

    for i in range(requests_per_limit):
        payload = {
            "messages": [
                {
                    "role": "user",
                    "content": "Write a very long story with as much detail as possible."
                }
            ],
            "max_tokens": limit,
            "temperature": 0,
            "stream": False
        }

        try:
            response = requests.post(URL, json=payload, timeout=180)

            if response.status_code != 200:
                print(f"Užklausa {i + 1}: KLAIDA, HTTP {response.status_code}")
                continue

            data = response.json()
            actual = data["usage"]["completion_tokens"]

            print(f"Užklausa {i + 1}: Limitas: {limit}, Sugeneruota: {actual}")

        except (requests.RequestException, ValueError, KeyError) as e:
            print(f"Užklausa {i + 1}: KLAIDA: {e}")
