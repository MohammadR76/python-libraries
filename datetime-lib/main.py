from _datetime import datetime

from datetime import datetime

date_string = "2026-07-01 14:30:00"
date_object = datetime.strptime(date_string, "%Y-%m-%d %H:%M:%S")

print(date_object)

persian_date = "1405/04/10"
date_obj = datetime.strptime(persian_date, "%Y/%m/%d")
print(date_obj)
