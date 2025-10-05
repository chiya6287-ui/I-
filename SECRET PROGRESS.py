import json
import time

class Greeting:
    def __init__(self, greet, receive):
        self.greet = greet
        self.receive = receive
    def Show_Greeting(self):
        print(f"\n{self.greet} & {self.receive}")

user_data = {}

greet = Greeting("HALLO", "WELLKOMMA")
greet.Show_Greeting()
user_data["greeting"] = f"{greet.greet} & {greet.receive}"

with open("user_data.txt", "w") as file:
    for key, value in user_data.items():
        file.write(f"{key}: {value}\n")

with open("user_data.json", "w") as file:
    json.dump(user_data, file, indent=4)

print("\n✅ Data saved successfully to 'user_data.txt' and 'user_data.json'")

class Person():
    def Person_Name(self):
        dic = {"male": "BOY", "female": "GIRL", "other": "TRANSGENDER"}
        attempts = 0

        while True:
            name = input("\nENTER NAME\n")
            try:
                if name.isdigit():
                    raise ValueError("\nNUMBERS ARE NOT ALLOWED")
                elif len(name) == 1 and name.isalpha():
                    raise ValueError("\nLETTERS ARE NOT ALLOWED")
                elif name == "masculine":
                    return dic.get("male")
                elif name == "feminine":
                    return dic.get("female")
                elif name == "not both":
                    return dic.get("other")
                else:
                    print("\nSORRY")
                    attempts += 1
            except ValueError as e:
                print(e)
                print("\nDONT WORRY KEEP TRY")
                attempts += 1


            if attempts >= 3:
                print("\nYOU HAVE TRIIED 3 TIMES, PLEASE WAIT 10 SECONDS BEFORE TRY AGAIN ....")
                time.sleep(10)
                attempts = 0

per = Person()
print("\n", per.Person_Name())

class Person():
    def Person_Age(self):
        while True:
            try:
                age = int(input("\nENTER  AGE\n"))
                return "YOUR CURRENT AGE : ", age
   
            except ValueError:
                print("\nINVALID INPUT, PLEASE ENTER A NUMBER")

per = Person()
print("\n", per.Person_Age()[1])

class Person():
    def Person_Id(self):
        while True:
            try:
                id_input = input("\nENTER ID\n")
                if id_input.isdigit() and len(id_input) == 13:
                    return id_input
            except ValueError:
                print("\nINVALID INPUT, PLEASE ENTER ID NUMBER")

per = Person()
print("\n", per.Person_Id())

class Order():
    def Order_Type(self):
        dic = {"breakfast": "BREAD N OUMLAT", "lunch": "MUTTON N DRINKS", "dinner": "FRUITS N JUICES"}
        while True:
            try:
                order = input("\nPLACE ORDER\n")
                if order == "fresh":
                    return dic.get("breakfast")
                elif order == "midway":
                    return dic.get("lunch")
                elif order == "night":
                    return dic.get("dinner")
                elif order.isdigit():
                    raise ValueError("\nNUMBERS ARE NOT ALLOWED")
                else:
                    print("\nSORRY, OUT REACH OF GETTING ORDER")
            except ValueError:
                print("\nDONT WORRY, KEEP TRY")

order = Order()
print("\n", order.Order_Type())

print("\ni = Ich \nwe = Wir \nYou = Du \nhe/she/it = Er/sie/es \nIhr = You all (informal) \nsie/Sie = They/You (formal)")

import json
import time
class Career():
    def Career_Option(self):
        dic = {"matriculation": "SSC", "Intermediate": "HSSC", "Bachlors": "HIGH SCHOOL DEGREE", "Diploma": "SKIll"}
        attempts = 0
        
        while True:
            try:
                career = input("\nCHOOSE CAREER LEVEL\n")
                if career.isdigit():
                    raise ValueError("\nNUMBERS ARE NOT ALLOWED")
                elif career.isalpha and len(career) == 1:
                    raise ValueError("\nLETTERS ARE NOT ALLOWED")
                elif career == "matric":
                    return dic.get("matriculation")
                elif career == "intermediate":
                    return dic.get("Intermediate")
                elif career == "bachlors":
                    return dic.get("Bachlors")
                elif career == "diploma":
                    return dic.get("Diploma")
                else:
                    print("\nSORRY, GIVE CAREER")
                    attempts += 1
            except ValueError as e:
                print(e)
                print("\nDONT WORRY, KEEP TRY")
                attempts += 1

            if attempts >= 3:
                print("\nSTOP, PLEASE WAIT FOR 10 SECONDS BEFORE TRY AGAIN ..... ")
                time.sleep(10)
                attempts = 0

car = Career()
print("\n", car.Career_Option())

with open("user_data.json", "w") as file:
    json.dump(user_data, file, indent=4)

print("\n ✅ Data saved to 'user_data.json'")

import time
class Work():
    def Work_Type(self):
        dic = {"Basic": "LABOUR WITH HANDSOME SALARY", "INtermediate": "TASKS WITH SOME RELAXES", "Professional": "MANAGEMENT WITH HIGH SALARY N PROTOCOLS"}
        attempts  = 0

        while True:
            try:
                level = input("\nENTER EDUCATION\n")
                if level.isdigit():
                    raise ValueError("\nNUMBERS ARE NOT ALLOWED")
                elif level.isalpha and len(level) == 1:
                    raise ValueError("\nLETTERS ARE NOT ALLOWED")
                elif level == "basic":
                    return dic.get("Basic")
                elif level == "intermediate":
                    return dic.get("INtermediate")
                elif level == "high":
                    return dic.get("Professional")
                else:
                    print("\nNOT RECOMMENDED")
                    attempts += 1

            except ValueError as e:
                print(e)
                print("\nDONT WORRY, KEEP TRY")
                attempts += 1

            if attempts >= 2:
                print("\nSTOP, PLEASE WAIT FOR 10 SECONDS BEFORE TRY AGAIN ..... ")
                time.sleep(10)
                attempts = 0

work = Work()
print("\n", work.Work_Type())

with open("user_data.txt", "w") as file:
    for key, value in user_data.items():
        file.write(f"{key}: {value}\n")

print("\n✅ Data saved successfully to 'user_data.txt'")

import time
class Work_Schdule():
    def Work_SChdule(self):
        dic = {"monday": "9am - 5pm", "tuesday": "9am - 5pm", "wednesday": "9am - 5pm", "thursday": "9am - 5pm", "thursday": "9am - 5pm", "friday": "9am -1pm & 2pm - 5pm"}
        attempts = 0
        while True:
            try:
                duty = input("\nDUTY\n")
                if duty.isdigit():
                    raise ValueError("\nNUMBERS ARE NOT ALLOWED")
                elif duty.isalpha() and len(duty) == 1:
                    raise ValueError("\nLETTERS ARE NOT ALLOWED")
                elif duty == 'day1':
                    return dic.get("monday")
                elif duty == 'day2':
                    return dic.get("tuesday")
                elif duty == 'day3':
                    return dic.get("wednesday")
                elif duty == 'day4':
                    return dic.get("thursday")
                elif duty == 'day5':
                    return dic.get("friday")
                elif duty == "saturday":
                    return "WEEKEND HOLIDAY"
                elif duty == "sunday":
                    return "WEEKEND HOLIDAY"
                else:
                    print("\nPLEASE STOP TO PROCEED")
                    attempts += 1

            except ValueError as e:
                print(e)
                print("\nDONT WORRY KEEP TRY")
                attempts += 1

            if attempts >= 2:
                print("\nPLEASE WAIT FOR SOME MOMENT BEFORE PROCEED AGAIN ...... ")
                time.sleep(10)
                attempts = 0

wo = Work_Schdule()
print("\n", wo.Work_SChdule())

with open("user_data.json", "w") as file:
    json.dump(user_data, file, indent=4)

print("\n✅ Data saved successfully to 'user_data.json'")


import json
import time

class Activities():
    def ExtraCurricular_Activities(self):
        dic = {"Asia_Leagues": "Cricket", "European_Leagues": "Soccer", "Jamaicans": "SPRINTTERS"}
        attempts = 0

        while True:
            try:
                sport = input("\nYOUR LIKE SPORT\n")
                if sport.isdigit():
                    raise ValueError("\nNUMBERS ARE NOT ALLOWED")
                elif sport.isalpha() and len(sport) == 1:
                    raise ValueError("\nLETTERS ARE NOT ALLOWED")
                elif sport == "street janoon":
                    return dic.get("Asian_Leagues")
                elif sport == "european street passion":
                    return dic.get("European_Leagues")
                elif sport == "youngsters strength":
                    return dic.get("Jamaicans")
                else:
                    print("\nYOU ARE NOT AT ANY STANDS")
                    attempts += 1

            except ValueError as e:
                print(e)
                print("\nDONT WORRY KEEP TRY")
                attempts += 1

            if attempts >= 2:
                print("\nSTOP PLEASE, WAIT FOR 10 SECONDS BEFORE TRY AGAIN")
                time.sleep(10)
                attempts = 0

activity = Activities()
print("\n", activity.ExtraCurricular_Activities())
                
with open("user_data.txt", "w") as file:
    for key, value in user_data.items():
        file.write(f"{key}: {value}\n")

with open("user_data.json", "w") as file:
    json.dump(user_data, file, indent=4)



print("\n✅ Data saved successfully to 'user_data.txt' and 'user_data.json'")



import json
import time

class Team():
    def Team_Category(self):
        dic = {"fast play": "INDIA", "GOOD PLAY": "AUSTRALIA", "disciplined play": "NEWZELAND", "hard play": "WESTINDIES", "do & die": "PAKISTAN"}
        attempts = 0

        while True:
            try:
                liking = input("\nYOUR LIKING\n")
                if liking.isdigit():
                    raise ValueError("\nNUMBERS ARE NOT ALLLOWED")
                elif liking.isalpha() and len(liking) == 1:
                    raise ValueError("\nLETTERS ARE NOT ALLOWED")
                elif liking == "T20":
                    return dic.get("fast play")
                elif liking == "test and ODI":
                    return dic.get("GOOD PLAY")
                elif liking == "athics":
                    return dic.get("disciplined play")
                elif liking == "stamina":
                    return dic.get("hard play")
                elif liking == "nothing to say":
                    return dic.get("do & die")
                else:
                    print("\nTHIS DOES NOT BELONGS TO LIKINNG")
                    attempts += 1

            except ValueError as e:
                print(e)
                print("\nDONT STOP KEEP TRY")
                attempts += 1

            if attempts >= 2:
                print("\nCLOSE PROCESS WAIT FOR 10 SECONDS BEFOORE TRY AGAIN")
                time.sleep(10)
                attempts = 0

team = Team()
print("\n", team.Team_Category())

with open("user_data.json", "w") as file:
    json.dump(user_data, file, indent = 4)

print("\n✅ Data saved successfully to 'user_data.json'")


import time
import json

class Property():
    def Ownership(self):
        dic = {"land": "elite & supreme authority", "tool": "not elite but valueable", "cash": "big card & father"}
        attempts = 0

        while True:
            try:
                assets = input("\nYOUR ASSETS\n")
                if assets.isdigit():
                    raise ValueError("\nNUMBERS ARE NOT ALLOWED")
                elif len(assets) == 1 and assets.isalpha():
                    raise ValueError("\nLETTERS ARE NOT ALLOWED")
                elif assets in dic:
                    return dic.get(assets)
                else:
                    print("\nTHIS IS NOTHING")
                    attempts += 1

            except ValueError as e:
                print(e)
                print("\nKEEP TRY")
                attempts += 1

            if attempts >= 2:
                print("\nPROCESS WAS ENDED PLEASE WAIT FOR 10 SECONDS BEFORE TRY AGAIN .... ")
                time.sleep(10)
                attempts = 0

property = Property()
print("\n", property.Ownership())

with open("user_data.json", "w") as file:
    json.dump(user_data, file, indent = 4)

print("\n✅ Data saved successfully to 'user_data.json'")    

import time
import json

class Status():
    def Social_Status(self):
        dic = {"elite": "EVERYTHING", "middle_class": "NOT EVERYTHING BUT HAVE GOOD LIFE", "lower_middle_class": "BASIC NEEDS", "poor": "NO LIFE"}
        attempts = 0

        while True:
            try:
                status = input("\YOUR POSITION\n")
                if status.isdigit():
                    raise ValueError("\nNUMBERS ARE NOT ALLOWED")
                elif status_input.isalpha() and len(status_input) == 1:
                    raise ValueError("\nLETTERS ARE NOT ALLOWED")
                elif status in dic:
                    return dic.get(status)
                else:
                    print("\nINVALID CHOOSEN")
                    attemppts += 1

            except ValueError as e:
                print(e)
                print("\nKEEP TRY")
                attempts += 1

            if attempts >= 2:
                print("\nPROCESS WERE CLOSED PLEASE WAIT 10 SECONDS BEFORE TRY AGAIN .... ")
                time.sleep(10)
                attempts = 0

stat = Status()
print("\n", stat.Social_Status())

with open("user_data.json", "w") as file:
    json.dump(user_data, file, indent = 4)

print("\n✅ Data saved successfully to 'user_data.json'")
