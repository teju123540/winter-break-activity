
total_slots = 50
parking = [0] * total_slots

def display_available():
    available = parking.count(0)
    print("Available slots:", available)

def vehicle_entry():
    if 0 in parking:
        slot = parking.index(0)
        parking[slot] = 1
        print("Vehicle parked successfully!")
        print("Allocated slot:", slot + 1)
    else:
        print("Parking is FULL!")

def vehicle_exit():
    slot = int(input("Enter slot number: "))

    if 1 <= slot <= total_slots:
        if parking[slot - 1] == 1:
            parking[slot - 1] = 0
            print("Vehicle exited successfully!")
            print("Slot released:", slot)
        else:
            print("Slot is already empty!")
    else:
        print("Invalid slot number!")

while True:
    print("\n--- SMART PARKING SYSTEM ---")
    print("1. Vehicle Entry")
    print("2. Vehicle Exit")
    print("3. Available Slots")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        vehicle_entry()
    elif choice == 2:
        vehicle_exit()
    elif choice == 3:
        display_available()
    elif choice == 4:
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
