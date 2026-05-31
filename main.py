import json
from datetime import datetime

with open("tips.json", "r") as file:
    data = json.load(file)

name = input("Enter your name: ")

print(f"\nHello, {name}! Welcome to Smart Student Assistant.\n")

while True:
    print("===== MENU =====")
    print("1. Generate Study Tip")
    print("2. Generate Motivation Quote")
    print("3. Display Current Date & Time")
    print("4. Exit")

    choice = input("\nEnter your choice (1-4): ")

    result = ""

    if choice == "1":
        result = data["study_tips"][0]
        print("\nStudy Tip:")
        print(result)

    elif choice == "2":
        result = data["motivation_quotes"][0]
        print("\nMotivation Quote:")
        print(result)

    elif choice == "3":
        result = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        print("\nCurrent Date & Time:")
        print(result)

    elif choice == "4":
        print("\nThank you for using Smart Student Assistant!")
        break

    else:
        print("\nInvalid Choice!")
        continue

    # Save output to text file
    with open("output.txt", "a") as file:
        file.write(f"{name}: {result}\n")
 
