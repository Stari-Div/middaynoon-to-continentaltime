print("Midday Noon to Continental Time")
print("Changes time to AM-PM time to Continental Time, or the other way.")
print("12hour clock to 24hour clock")
print("")
print("Choose a option")
print("1. 12h to 24h")
print("2. 24h to 12h")

option = input("--> ")

if option == "1":
    hour = int(input("Enter hour --> "))
    hourampm = input("AM or PM --> ")

    if hourampm == "AM":
        answer = hour

        print("Your Continental time is", answer)
    if hourampm == "PM":
        answer = hour + 12

        print("Your Continental time is", answer)

if option == "2":
    hour = int(input("Enter continental hour --> "))

    if hour < 12:
        answer = hour

        print("Your time is", answer,"AM")
    if hour > 12:
        answer = hour - 12

        print("Your time is", answer,"PM")