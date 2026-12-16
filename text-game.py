hook = ("Emergency sirens blare. \n  The blast doors are locked and main power is offline. \n  Find a way to restore power and escape through the Main Airlock.")
print("=== POWER DOWN AT SECTOR 7 ===")
print(hook)

current_room = ("control_room")
inventory = []
game_running = True
power_restored = False
safe_unlocked = False

while game_running == True:
    if current_room == "control_room":
        print("You are in the Control Room. Emergency red lights flash above a dead main console, and a heavy magnetic door is jammed to the east.\nExits: west, north, east")
    elif current_room == "storage_closet":
        print("You are in the Storage Closet. Dusty shelves hold spare cables and old monitors, and a half-open metal toolbox sits on the floor.\nExits: east")
    elif current_room == "security_office":
        print("You are in the Security Office. Monitors flicker with static behind a cluttered desk, and an electronic safe sits in the corner.\nExits: west, south")
    elif current_room == "server_room":
        print("You are in the Server Room. Loud cooling fans hum beside tall black server racks. A yellow sticky note is taped to Rack #4.\nExits: south")
    elif current_room == "main_airlock":
        print("You are in the Main Airlock. A massive steel blast door blocks your escape, with a glowing green card reader mounted beside it.\nExits: north")
    command = input("> ").lower().strip()
    if command == "quit":
        game_running = False
        print("Goodbye G")
    elif command == "west" or command == "go west":
        if current_room == "control_room":
            current_room = "storage_closet"
            print("You had left the control room")
        elif current_room == "security_office":
            current_room = "control_room"
            print("You had left the security room")
        else:
            print("You can't go west from here")
    elif command == "east" or command == "go east":
        if current_room == "storage_closet":
            current_room = "control_room"
        elif current_room == "control_room":
            if power_restored == True:
                current_room = "security_office"
                print("You entered the security office")
            else:
                print("The magnetic door is jammed, try to restore the power...")
        else:
            print ("You can't go east from here.")
    elif command == "north" or command == "go north":
        if current_room == "control_room":
            current_room = "server_room"
        elif current_room == "main_airlock":
            current_room = "security_office"
        else:
            print("You can't go north from here.")
    elif command == "south" or command == "go south":
        if current_room == "server_room":
            current_room = "control_room"
        elif current_room == "security_office":
            current_room = "main_airlock"
        else:
            print ("You can't go south from here.")
    elif command == "inventory" or command == "inv" or command =="i":
        
        if len(inventory) == 0:
            print(" Your inv is empty")
        else:
            print(inventory)
    elif command == "get fuse" or command == "take fuse":
        if current_room == "storage_closet":
            if "fuse" in inventory or power_restored == True:
                print("The toolbox is already empty")
            else:
                inventory.append("fuse")
                print("You picked up the heavy-duty fuse.")
        else:
            print("There's no fuse to take here")
    elif command == "use fuse" or command == "fix power" or command =="restore power":
        if current_room == "control_room" and "fuse" in inventory:
            power_restored = True
            inventory.remove("fuse")
            print("Main console had powered-up, the east magnetic door sways opened")
        else:
            print("You can't restore power right now.")
    elif command == "read note" or command == "examine note" or command =="look at note":
        if current_room == "server_room":
            print("Yellow sticker had a PIN 7394")
        else:
            print("There's no note to read here.")
    

            

        
        
    
    

    






