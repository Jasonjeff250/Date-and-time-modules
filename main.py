#a program to display today's date and time
from datetime import datetime
#get the current date and time
current_datetime = datetime.now()
print(f"The current datetime:{current_datetime.strftime("%Y %m-%d %H:%M")}")
