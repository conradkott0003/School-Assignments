#import datetime
from datetime import datetime, timedelta

#Creating variables to represent days of the year.
day_one_2023 = datetime(2023, 1,1)
day_end_2023 = datetime(2024, 1,1)

#Calculating the number of days in 2023
days_in_2023: timedelta = day_end_2023 - day_one_2023

#Output of the calculation
print("Number of days in 2023 is " + str(days_in_2023.days) + " days.")
# simplified version
d1 = datetime(2023, 1,1)
d2 = datetime(2024, 1,1)
d3 = d2 - d1

print("Days in 2023 = "+ str(d3.days))
