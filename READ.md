elif command == "read note" or command == "examine note" or command == "look note":
        if current_room == "server_room":
            print("The yellow sticky note reads: Safe PIN is 7394.")
        else:
            print("There's no note to read here.")
    elif command == "open safe" or command == "unlock safe" or command == "use safe":
        if current_room == "security_office":
            if safe_unlocked == True:
                print("The safe is already open.")
            else:
                pin = input("Enter 4-digit PIN: ").strip()
                if pin == "7394":
                    safe_unlocked = True
                    inventory.append("keycard")
                    print("Click! The safe pops open and you grab a keycard.")
                else:
                    print("ACCESS DENIED.")
        else:
            print("There's no safe here.")
    elif command == "use keycard" or command == "escape" or command == "open door":
        if current_room == "main_airlock" and "keycard" in inventory:
            print("The card reader flashes green. The blast door unseals and you escape Sector 7!")
            game_running = False
        else:
            print("You need the keycard at the Main Airlock to escape.")
    else:
        print("Unknown command.")