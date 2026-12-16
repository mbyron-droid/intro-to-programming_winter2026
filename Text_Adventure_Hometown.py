import time

Name = input("Hello traveller! What is your name?")
print(f"Very nice to meet you, {Name}!")
time.sleep(1.5)
print(f"Well {Name} there are two roads")
time.sleep(2)
print("Road 1 may be treacherous but there are great rewards")
time.sleep(2.5)
print("Road two is much easier travelling but less rewards")
time.sleep(2.6)
travel_location = input(f"Now {Name} Road 1 or Road 2 which will you choose?").lower().strip()
if travel_location == "road1":
    print("Alright ff") d