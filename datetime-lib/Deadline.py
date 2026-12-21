from datetime import datetime


def days_until_deadline(deadline_date):
    now = datetime.now()
    remaining = deadline_date - now

    if remaining.total_seconds() < 0:
        late_days = abs(remaining.days)
        return f"Deadline passed! {late_days} day(s) late"
    elif remaining.total_seconds() < 86400:
        return "Deadline is within 24 hours!"
    else:
        return f"You have {remaining.days} day(s) left"


deadline = datetime(2026, 8, 3, 23, 59, 59)
print(days_until_deadline(deadline))
