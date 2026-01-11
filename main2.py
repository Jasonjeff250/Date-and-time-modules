import random
import datetime
import calendar
def get_date(user_input):
    date_string=input(f"{user_input} (DD-MM-YYYY)")
    day, month, year = map(int, date_string.split("-"))
    return  datetime.date(day, month, year)
#start date and end date
start_date=get_date("Enter the start date:")
end_date=get_date('Enter end date')
#swap the end date and start date
if start_date>end_date:
    start_date, end_date = end_date, start_date
#generate a random date
delta=end_date-start_date#time between
random_days=random.randint(0,delta.days)#generate a random day in between
random_date=start_date+datetime.timedelta(days=random_days) 
random_time=datetime.time(
    random.randint(0,23),#random hour
    random.randint(0,59),#random minute

)
random_datetime=datetime.datetime.combine(random_date,random_time)#combine into one
#output
print("Random date and time:",random_time.strftime("%Y-%m-%d %H:%M"))
print("Day of the Week:", calendar.day_name[random_datetime.weekday()])
