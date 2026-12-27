import os
import requests
from dotenv import load_dotenv

load_dotenv()

ORG_ID = os.getenv("SARVAM_ORG_ID")
WORKSPACE_ID = os.getenv("SARVAM_WORKSPACE_ID")
API_KEY = os.getenv("SARVAM_API_KEY")

url = (
    f"https://apps.sarvam.ai/api/outbounds/v1/orgs/{ORG_ID}"
    f"/workspaces/{WORKSPACE_ID}/outbounds"
)

headers = {
    "Content-Type": "application/json",
    "X-API-Key": API_KEY,
}


def trigger_outbound_call(
    to_number: str,
    lead_id: str = "lead_001",
    student_name: str = "",
    preferred_course: str = "",
    opening_message: str | None = None,
):
    payload = {
        "app_config": {
            "app_id": os.getenv("SARVAM_APP_ID"),
            "app_version": int(os.getenv("SARVAM_APP_VERSION", "7")),
            "app_type": "agent",
            "connection_config": {
                "connection_id": os.getenv("SARVAM_CONNECTION_ID"),
                "agent_phone_number": os.getenv("SARVAM_AGENT_PHONE_NUMBER"),
            },
            "agent_variables": {
                "call_outcome": "",
                "call_summary": "",
                "email": "",
                "human_handoff": "",
                "phone_number": to_number,
                "preferred_course": preferred_course,
                "student_name": student_name,
            },
        },
        "user_config": {
            "user_phone_number": to_number,
        },
        "webhook_config": {
            "url": os.getenv("ZAPIER_WEBHOOK_URL"),
            "metadata": {
                "lead_id": lead_id,
            },
        },
    }

    if opening_message:
        payload["app_config"]["app_overrides"] = {
            "initial_bot_message": opening_message,
        }

    response = requests.post(url, headers=headers, json=payload, timeout=30)
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    target_number = os.getenv("TEST_PHONE_NUMBER", "+91XXXXXXXXXX")
    result = trigger_outbound_call(to_number=target_number)
    print("Call triggered:", result)