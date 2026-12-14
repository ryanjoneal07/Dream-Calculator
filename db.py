import sqlite3
from datetime import *
import random

DB = "dreams.db"

con = sqlite3.connect(DB)
cur = con.cursor()

def setup():
    cur.execute("""CREATE TABLE IF NOT EXISTS dreams(day, dayStress, foodQuality, 
        dayActivity, screenTime, daysToBigEvent, vividness, lucidity, newness,
        peacefulness, location)""")
    con.commit()

def ask_data(is_testing: bool):
    if is_testing:
        while True:
            try:
                todayYN = input("Are you predicting for today? (Y/N):\n").upper()
                if todayYN == "Y":
                    day = date.today().isoformat()
                    break
                elif todayYN == "N":
                    while True:
                        try:
                            day = input("Enter the date (YYYY-MM-DD):\n")
                            day = date.fromisoformat(day).isoformat()
                            break
                        except:
                            print("Invalid date.\n")
                    break
            except:
                print("Invalid input.\n")
    while True:
        try:
            print("Enter valid initial conditions:\n")
            dayStress = int(input("number (0-10) to describe dayStress, 10 is most:\n"))
            foodQuality = int(input("number (0-10) to describe foodQuality, 10 is most:\n"))
            dayActivity = int(input("number (0-10) to describe dayActivity, 10 is most:\n"))
            screenTime = int(input("number (0-16) to describe screenTime, 16 is most:\n"))
            daysToBigEvent = int(input("number (0-50) to describe daysToBigEvent, 50 is most\n"))

            if (dayStress <= 10 and dayStress >= 0
                and foodQuality <= 10 and foodQuality >= 0
                and dayActivity <= 10 and dayActivity >= 0
                and screenTime <= 16 and screenTime >= 0
                and daysToBigEvent <= 50 and daysToBigEvent >= 0):
                break
        except:
            print("Your input was not valid.\n")
    if not is_testing:
        while True:
            try:
                print("Enter valid final conditions:\n")
                vividness = int(input("number (0-10) to describe vividness, 10 is most:\n"))
                lucidity = int(input("number (0-10) to describe lucidity, 10 is most:\n"))
                newness = int(input("number (0-10) to describe newness, 10 is most:\n"))
                peacefulness = int(input("number (0-10) to describe peacefulness, 10 is most:\n"))
                location = input("String to describe location (all lowercase, _ for spaces):\n")
                if (vividness <= 10 and vividness >= 0
                    and lucidity <= 10 and lucidity >= 0
                    and newness <= 10 and newness >= 0
                    and peacefulness <= 10 and peacefulness >= 0):
                    break
            except:
                print("Your input was not valid.\n")
    if is_testing:
        return {
            "day": day,
            "dayStress": dayStress,
            "foodQuality": foodQuality,
            "dayActivity": dayActivity,
            "screenTime": screenTime,
            "daysToBigEvent": daysToBigEvent,
        }
    else:
        return {
            "dayStress": dayStress,
            "foodQuality": foodQuality,
            "dayActivity": dayActivity,
            "screenTime": screenTime,
            "daysToBigEvent": daysToBigEvent,
            "vividness": vividness,
            "lucidity": lucidity,
            "newness": newness,
            "peacefulness": peacefulness,
            "location": location,
        }

def add_data():
    data = ask_data(False)

    cur.execute("""INSERT INTO dreams(day, dayStress, foodQuality, 
        dayActivity, screenTime, daysToBigEvent, vividness, lucidity, newness,
        peacefulness, location) VALUES(?,?,?,?,?,?,?,?,?,?,?)""", 
        (date.today().isoformat(), data["dayStress"], data["foodQuality"], data["dayActivity"],
        data["screenTime"], data["daysToBigEvent"], data["vividness"], data["lucidity"],
        data["newness"], data["peacefulness"], data["location"]))
    con.commit()

def read_data():
    data = cur.execute("SELECT * FROM dreams")
    print(data.fetchall())

def uncommit_data():
    whichDay = input("Enter the date you wish to delete (YYYY-MM-DD):\n")
    try:
        datetime.strptime(whichDay, "%Y-%m-%d")
        cur.execute("DELETE FROM dreams WHERE day = ?", (whichDay,))
        con.commit()
        if cur.rowcount:
            print(f"Deleted {cur.rowcount} row(s) from day {whichDay}.\n")
        else:
            print(f"No rows were found for {whichDay}.\n")
    except:
        print("A valid day was not entered.\n")

def erase_data():
    randomNumber = f"{random.randint(0,99999):05d}"
    YesOrNo = input("Are you sure? enter " + randomNumber + " to erase.\n")
    if YesOrNo == randomNumber:
        cur.execute("DELETE FROM dreams")
        con.commit()
    else:
        print("The valid number was not entered.\n")

def close_con():
    con.commit()
    cur.close()
    con.close()

setup()