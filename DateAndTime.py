import datetime
from datetime import date

my_time = datetime.time(2,20,45,50)
print(my_time.hour)
print(my_time.minute)
print(my_time.second)
print(my_time.microsecond)

my_date = datetime.date.today()
print(my_date)

date1 = date(2024,11, 8)
date2 = date(2023, 12, 1)
print(date1-date2)

