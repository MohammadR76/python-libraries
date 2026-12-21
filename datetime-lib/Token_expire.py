from datetime import datetime, timedelta


def is_token_expired(created_at, expiry_hours=24):
    now = datetime.now()
    expiry_time = created_at + timedelta(hours=expiry_hours)

    return now > expiry_time


token_created = datetime(2026, 7, 30, 10, 0, 0)
if is_token_expired(token_created):
    print("Token Expired")
else:
    print("Token Valid")
