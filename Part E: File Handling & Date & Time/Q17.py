# Write a program to get today’s date and time in this format: YYYY-MM-DD HH:MM:SS.

from datetime import datetime

current_datetime = datetime.now()
formated_datetime = current_datetime.strftime("%Y-%m-%d %H:%M:%S")

print(f"Date and Time: {formated_datetime}")

