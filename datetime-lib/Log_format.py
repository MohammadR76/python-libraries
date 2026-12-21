from datetime import datetime


def log_message(message, level="INFO"):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] [{level}] {message}")


log_message(15 * "-" + "Start" + 15 * "-")
log_message("Error: Connection to Database", level="ERROR")
