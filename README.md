# Afyanalytics Platform Integration

## Setup
1. Clone the repo
2. Create a `.env` file with your credentials (see `.env.example`)
3. Install dependencies: `pip install -r requirements.txt`
4. Run: `python main.py`

## How the Handshake Flow Works
1. `initiate_handshake()` sends platform credentials to `/initiate-handshake`
   and receives a short-lived handshake token (15 min expiry).
2. `complete_handshake()` immediately sends that token to `/complete-handshake`
   and receives a long-lived access token + refresh token.

## How Expiry is Handled
- The two steps run sequentially in the same script run, completing well within 15 minutes.
- If `/complete-handshake` returns a failure (e.g. expired token), the error is logged
  and a new handshake can be re-initiated by re-running the script.
- Expired tokens are never reused.