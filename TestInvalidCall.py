
import requests

URL = "http://127.0.0.1:5000/v1/chat/completions"

REQUESTS_PER_CASE = 3

valid_payload = {
    "messages": [
        {
            "role": "user",
            "content": "Say hello."
        }
    ],
    "max_tokens": 20
}

invalid_requests = {
    "Missing messages field": {
        "type": "json",
        "payload": {}
    },

    "Incorrect messages type (integer)": {
        "type": "json",
        "payload": {
            "messages": 123
        }
    },

    "Malformed JSON (missing colon)": {
        "type": "raw",
        "payload": '{"messages" ["role": "user", "content": "Hello"]}'
    }
}

total_invalid = 0
rejected_invalid = 0

total_valid = 0
successful_valid = 0


def send_invalid_request(name, request_data):
    global total_invalid, rejected_invalid

    total_invalid += 1

    try:
        if request_data["type"] == "json":
            response = requests.post(
                URL,
                json=request_data["payload"],
                timeout=30
            )
        else:
            response = requests.post(
                URL,
                data=request_data["payload"],
                headers={"Content-Type": "application/json"},
                timeout=30
            )

        status = response.status_code

        print(f"{name}: HTTP {status}")

        if 400 <= status < 500:
            rejected_invalid += 1
            print("Rezultatas ATITINKA kriterijų")
        else:
            print("Rezultatas NEATITINKA kriterijaus")

    except requests.RequestException as e:
        print(f"Klaida siunčiant netaisyklingą užklausą: {e}")


def send_valid_request():
    global total_valid, successful_valid

    total_valid += 1

    try:
        response = requests.post(
            URL,
            json=valid_payload,
            timeout=120
        )

        status = response.status_code

        print(f"Taisyklinga užklausa po klaidų: HTTP {status}")

        if 200 <= status < 300:
            successful_valid += 1
            print("Rezultatas ATITINKA kriterijų")
        else:
            print("Rezultatas NEATITINKA kriterijaus")

    except requests.RequestException as e:
        print(f"Serveris nepasiekiamas: {e}")


# Execute all three test cases.
for name, request_data in invalid_requests.items():

    print("\n====================================")
    print(f"TESTAS: {name}")
    print("====================================")

    # Send 3 invalid requests.
    for i in range(REQUESTS_PER_CASE):
        print(f"\nNetaisyklinga užklausa {i + 1}:")
        send_invalid_request(name, request_data)

    # Check whether the server still works.
    print("\nTikrinamas serverio veikimas:")
    send_valid_request()


# Final results.
print("\n========== TESTO REZULTATAI ==========")

print(
    f"Netaisyklingos užklausos: "
    f"{rejected_invalid}/{total_invalid} atmesta"
)

print(
    f"Taisyklingos užklausos: "
    f"{successful_valid}/{total_valid} sėkmingos"
)

if (
    rejected_invalid == total_invalid
    and successful_valid == total_valid
):
    print("\nTestai praėjo.")
else:
    print("\nTestai nepraėjo.")
