"""Send synthetic monitoring events to a local OpenAIOps instance."""
import json
from urllib.request import Request, urlopen

def main():
    for resource in ("web-01", "db-01"):
        for _ in range(3):
            payload = dict(source="demo", resource=resource, signature="high_cpu", severity="warning")
            req = Request("http://127.0.0.1:8000/events", data=json.dumps(payload).encode(), headers={"Content-Type":"application/json"})
            with urlopen(req, timeout=5) as response:
                print(response.read().decode())

if __name__ == "__main__":
    main()
