car_started = False

while True:
    command = input("> ").lower()

    if command == "start":
        if car_started:
            print("Car is already started.")
        else:
            car_started = True
            print("Car started...")
    elif command == "stop":
        if not car_started:
            print("Car is already stopped.")
        else:
            car_started = False
            print("Car stopped.")
    elif command == "help":
        print("Commands:")
        print("  start - to start the car")
        print("  stop  - to stop the car")
        print("  quit  - to exit the game")
    elif command == "quit":
        print("Exiting game.")
        break
    else:
        print("I don't understand that command.")
