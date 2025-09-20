import random 
import time


def random_Date(star_date, end_date):
    print("I will give a random day from",star_date,"to",end_date)
    r = random.random()
    df = '%m/%d/%Y'
    print(time.strptime(star_date, df))
    startime = time.mktime(time.strptime(star_date, df))
    print(startime)
    end_time = time.mktime(time.strptime(end_date, df))
    random_time = startime + r * (end_time - startime)
    random_date = time.strftime(df, time.localtime(random_time))
    return random_date

print("The random date is",random_Date("1/11/2000", "1/11/2019"))
 