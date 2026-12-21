from datetime import datetime, timedelta


def set_reminder(task_name, remind_after_hours):
    now = datetime.now()
    remind_at = now + timedelta(hours=remind_after_hours)

    print(f"Task: {task_name}")
    print(f"Time now: {now.strftime('%Y-%m-%d %H:%M')}")
    print(f"Remind at: {remind_at.strftime('%Y-%m-%d %H:%M')}")

    return remind_at


set_reminder("Team Meeting", remind_after_hours=2)
