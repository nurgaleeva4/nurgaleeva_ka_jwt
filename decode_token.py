from jose import jwt

token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJrczlzdGIuYUBleGFtcGxlLmNvbSIsInNjb3BlcyI6IiIsImV4cCI6MTc3NjA4NTEzN30..UEzNcmFBHAkS_-bPUdEUgcU5Y_GoIs5kBuAX8WNYuDw"
secret_key = "change_this_in_production_please"

try:
    payload = jwt.decode(token, secret_key, algorithms=["HS256"])
    print("Token is VALID")
    print(f"Subject (email): {payload.get('sub')}")
    print(f"Expires: {payload.get('exp')}")
    print(f"Full payload: {payload}")
except Exception as e:
    print(f"Error: {e}")