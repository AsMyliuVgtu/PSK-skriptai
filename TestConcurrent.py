
import requests
import time
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

URL = "http://127.0.0.1:5000/v1/chat/completions"

CONCURRENCY_LEVELS = [2, 5]

payload = {
    "messages": [
        {
            "role": "user",
            "content": "Explain photosynthesis in simple terms."
        }
    ],
    "max_tokens": 20,
    "temperature": 0
}


def send_request(barrier):
    try:
        barrier.wait()
        start_time = time.perf_counter()

        response = requests.post(
            URL,
            json=payload,
            timeout=180
        )

        duration = time.perf_counter() - start_time

        return {
            "status": response.status_code,
            "duration": duration
        }

    except requests.RequestException as e:
        return {
            "status": 0,
            "duration": None,
            "error": str(e)
        }


for concurrent_requests in CONCURRENCY_LEVELS:

    print("\n====================================")
    print(f"{concurrent_requests} užklausų vienu metu")
    print("====================================")

    barrier = Barrier(concurrent_requests)

    batch_start = time.perf_counter()

    with ThreadPoolExecutor(
        max_workers=concurrent_requests
    ) as executor:

        futures = [
            executor.submit(send_request, barrier)
            for _ in range(concurrent_requests)
        ]

        results = [future.result() for future in futures]

    total_time = time.perf_counter() - batch_start

    successful = sum(
        200 <= result["status"] < 300
        for result in results
    )

    failed = concurrent_requests - successful

    print("\nRezultatai:")

    for i, result in enumerate(results):
        print(
            f"Užklausa {i + 1}: "
            f"HTTP {result['status']}, "
            f"Atsakymo laikas: "
            f"{result['duration']:.2f} sekundės"
            if result["duration"] is not None
            else f"Request {i + 1}: KLAIDA - {result.get('error')}"
        )

    print("\nApibendrinimas:")
    print("Užklausos:", concurrent_requests)
    print("Sėkmingos:", successful)
    print("Nesėkmingos:", failed)
    print(f"Laikas vykdymui: {total_time:.2f} sekundės")

    if successful == concurrent_requests:
        print("Testai praėjo.")
    else:
        print("Testai nepraėjo.")
