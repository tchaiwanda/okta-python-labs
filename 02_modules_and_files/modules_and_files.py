import os
import datetime

print("Current working directory:", os.getcwd())
print("Today's date:", datetime.date.today())

log_entry = f"[{datetime.datetime.now()}] Script executed successfully. \n"
with open("activity.log", "a") as log_file:
	log_file.write(log_entry)

print("Log entry written to activity.log")
