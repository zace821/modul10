import os
from datetime import datetime
from datetime import date as Date
from msvcrt import getwch
import time

os.system("cls")






assigment = input("Vilken upgift vill du köra?")

if assigment == "1":
    os.system("cls")
    print(datetime.now().strftime("%d %b %Y, %A,  Tid: %X"))

if assigment == "2":
    poland_invasion = datetime(1939, 9, 1)
    print(f"visste du att Nazisterna invaderad Polen vid datumet: {poland_invasion.strftime("%Y, %d %B")}")

if assigment == "3":

    while True: 
        print(datetime.now().strftime("%X"))
        time.sleep(1)
        os.system("cls")

if assigment == "4":
    stopp_watch = True
    Time = 1
    while stopp_watch:
        print(Time)
        
        time.sleep(1)
        Time = Time + 1
        
if assigment == "5":
    print(datetime.now().strftime("%d %B %Y"))
if assigment == "6":
    print(datetime.now().strftime("%d %b %Y"))
        
        



