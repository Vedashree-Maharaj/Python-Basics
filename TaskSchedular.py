import schedule
import time
import datetime

def fun_minute():
    print("Current time is:")
    print(datetime.datetime.now())
    print("Schedular executed after minute")

def fun_Hour():
    print("Current time is:")
    print(datetime.datetime.now())
    print("Schedular executed after Hour")

def fun_Day():
    print("Current time is:")
    print(datetime.datetime.now())
    print("Schedular executed after Day")

def fun_Afternoon():
    print("Current time is:")
    print(datetime.datetime.now())
    print("Schedular executed at 12")

def main():
    print("Python Job Schedular")
    print(datetime.datetime.now())

    schedule.every(1).minutes.do(fun_minute)
    schedule.every().hour.do(fun_Hour)
    schedule.every().day.at("00:00").do(fun_Afternoon)
    schedule.every().sunday.do(fun_Day)
    schedule.every().saturday.at("18:30").do(fun_Day)

    while True:
        schedule.run_pending()
        time.sleep(1) 

if __name__ == "__main__":
    main()   

    