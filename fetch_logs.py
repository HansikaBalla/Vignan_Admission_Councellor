import os
from datetime import datetime, timedelta, timezone
import requests
from dotenv import load_dotenv

load_dotenv()

ORG_ID = os.getenv("SARVAM_ORG_ID")
WORKSPACE_ID = os.getenv("SARVAM_WORKSPACE_ID")
APP_ID = os.getenv("SARVAM_APP_ID")

url = (
    f"https://apps.sarvam.ai/api/analytics/v1/"
    f"{ORG_ID}/{WORKSPACE_ID}/{APP_ID}/interactions"
)


def fetch_interactions(
    start_datetime: str | None = None,
    end_datetime: str | None = None,
    limit: int = 20,
    offset: int = 0,
):
    now = datetime.now(timezone.utc)
    if not end_datetime:
        end_datetime = now.isoformat().replace("+00:00", "Z")
    if not start_datetime:
        start_datetime = (now - timedelta(days=7)).isoformat().replace("+00:00", "Z")

    api_key = os.getenv("SARVAM_API_KEY")
    if not api_key:
        raise RuntimeError("SARVAM_API_KEY must be set to fetch interactions")

    params = {
        "start_datetime": start_datetime,
        "end_datetime": end_datetime,
        "limit": limit,
        "offset": offset,
    }
    headers = {"X-API-Key": api_key}

    response = requests.get(url, headers=headers, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    data = fetch_interactions(limit=20, offset=0)
    print(data)