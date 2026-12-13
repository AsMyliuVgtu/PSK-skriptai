import requests

URL = "http://127.0.0.1:5000/v1/chat/completions"

stream_options = [False, True]
requests_per_option = 5

for stream_value in stream_options:
    print("\n--------------------------------------")
    print(f"Testuojamas stream={stream_value}")
    print("--------------------------------------")

    for i in range(requests_per_option):
        payload = {
            "messages": [
                {
                    "role": "user",
                    "content": "Write a long story with as much detail as possible."
                }
            ],
            "max_tokens": 100,
            "stream": stream_value
        }

        try:
            response = requests.post(URL,json=payload,stream=stream_value,timeout=180)
            print(f"\nUžklausa {i + 1}: HTTP {response.status_code}")

            if not (200 <= response.status_code < 300):
                print("Gautas ne 2xx HTTP atsakymas")
                continue

            if stream_value:
                chunks = 0
                finished = False

                for line in response.iter_lines(decode_unicode=True):
                    if not line:
                        continue

                    if line == "data: [DONE]":
                        finished = True
                        break

                    if line.startswith("data:"):
                        chunks += 1

                print(f"Gautu duomenu daliu skaicius: {chunks}")

            else:
                data = response.json()

                if "choices" in data and len(data["choices"]) > 0:
                    print("Gautas vientisas JSON atsakymas.")
                else:
                    print("Gautas nevientisas JSON atsakymas")

        except (requests.RequestException, ValueError) as e:
            print(f"Užklausa {i + 1}: KLAIDA: {e}")