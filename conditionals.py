raw_input: str = input("enter a number from 1 to 10\n").strip()
users_input: int = int(raw_input)

if users_input < 5 and users_input > 0:
    print("less than fife\n")
elif users_input == 5:
    print("exactly five\n")
elif users_input > 5 and users_input <= 10:
    print("more than five\n")
else:
    print("you have not met the input conditions!!!\n")

users_str: str = input("enter a some string please\n").strip()

match users_str:
    case "":
        print("string is empty\n")
    case _ if len(users_str) < 3:
        print("its too shirt\n")
    case _:
        print(f"accepted: {users_str}\n")


users_grade: str = input(
    "Enter a Category from A to F please\n").strip().upper()

match users_grade:
    case _ if len(users_grade) > 1 or users_grade not in ("A", "B", "C", "D", "E", "F"):
        print("INCORRECT INPUT\n")
        print("INCORRECT INPUT\n")
    case "A":
        print("Category A: Motorcycles\n")
    case "B":
        print("Category B: Passenger Cars\n")
    case "C":
        print("Category C: Trucks/LGVs\n")
    case "D":
        print("Category D: Buses\n")
    case "E":
        print("Category E: Trailers\n")
    case "F":
        print("Category F: Tractors\n")

users_name: str = input("Please provide your name: \n").strip()
words: str = users_name.split()

while True:
    try:
        users_age: int = int(input("Your age: \n").strip())
    except ValueError:
        print("Please enter a valid age")
        continue
    break

# There is an error here because of a variable users_age that contains 0.
if words[0].isupper() and users_age >= 18:
    print(f"Your welcome {users_name}\n")
if words[0].islower():
    print("Please write your name with a capital letter.\n")
if users_age < 18:
    print("You is too small\n")
