    elif command == "open safe" or command == "unlock safe" or command == "use safe":
        if current_room == "security_office":
            print("You unlocked the safe.")
        else:
            print("There's no safe here.")
        if safe_unlocked == True:
            print("Safe is already opened")
        else:
            pin = input("Enter 4-digit PIN").strip()
            if pin == "7394":
                safe_unlocked = True
                inventory.append("keycard")
                print("The safe pops open u and grab the keycard")
            else:
                print("Access denied.")