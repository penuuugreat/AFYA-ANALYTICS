import requests
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
PLATFORM_NAME = os.getenv("PLATFORM_NAME")
PLATFORM_KEY = os.getenv("PLATFORM_KEY")
PLATFORM_SECRET = os.getenv("PLATFORM_SECRET")
CALLBACK_URL = os.getenv("CALLBACK_URL", "https://example.com/callback")


def initiate_handshake():
    """Step 1: Initiate handshake and retrieve handshake token."""
    url = f"{BASE_URL}/initiate-handshake"
    payload = {
        "platform_name": PLATFORM_NAME,
        "platform_key": PLATFORM_KEY,
        "platform_secret": PLATFORM_SECRET,
        "callback_url": CALLBACK_URL
    }

    print("\n--- INITIATING HANDSHAKE ---")
    print(f"POST {url}")
    print(f"Payload: {payload}\n")

    response = requests.post(url, json=payload)
    data = response.json()

    if not data.get("success"):
        print(f"[FAILED] Initiate handshake: {data}")
        return None

    token = data["data"]["handshake_token"]
    expires_at = data["data"]["expires_at"]
    expires_in = data["data"]["expires_in_seconds"]

    print(f"[SUCCESS] Handshake token: {token}")
    print(f"Expires at: {expires_at} ({expires_in}s from now)")

    return token


def complete_handshake(handshake_token):
    """Step 2: Complete handshake using the token."""
    url = f"{BASE_URL}/complete-handshake"
    payload = {
        "handshake_token": handshake_token,
        "platform_key": PLATFORM_KEY
    }

    print("\n--- COMPLETING HANDSHAKE ---")
    print(f"POST {url}")
    print(f"Payload: {payload}\n")

    response = requests.post(url, json=payload)
    data = response.json()

    if not data.get("success"):
        print(f"[FAILED] Complete handshake: {data}")
        return None

    access_token = data["data"]["access_token"]
    refresh_token = data["data"]["refresh_token"]
    expires_at = data["data"]["expires_at"]

    print(f"[SUCCESS] Access token: {access_token}")
    print(f"Refresh token: {refresh_token}")
    print(f"Token expires at: {expires_at}")

    return data["data"]


def run():
    try:
        # Step 1
        handshake_token = initiate_handshake()
        if not handshake_token:
            print("[ERROR] Could not get handshake token. Aborting.")
            return

        # Step 2 — must happen within 15 minutes
        auth_data = complete_handshake(handshake_token)
        if auth_data:
            print("\n[AUTH COMPLETE] Platform successfully authenticated.")
        else:
            print("\n[AUTH FAILED] Could not complete handshake.")

    except requests.exceptions.ConnectionError:
        print("[ERROR] Network error — could not reach the API.")
    except requests.exceptions.Timeout:
        print("[ERROR] Request timed out.")
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")


if __name__ == "__main__":
    run()