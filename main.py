from player import Player 
from room import build_room_map
from computer import place_computers
from beast import Beast


def main():
    """Test running a basic room navigation test.

    Primary author: Amy Tran

    Side Effects:
        Displays room information and accepts player input.
    """
    rooms = build_room_map()
    player = Player()

    # Places computers throughout the map
    computers = place_computers(rooms)

    beast = Beast(rooms)

    # computers IDs that need to be hacked
    required_computers = {computer.computer_id for computer in computers}
    
    # Displays computer locations for testing WILL DELETE LATER
    print("\nComputers placed:")
    for computer in computers:
        print(f"Computer {computer.computer_id}: Room {computer.computer_location}")
    
    # #Testing a computer to hack
    # test_computer = computers[0]
    
    # print(f"\nTesting Computer {test_computer.computer_id}")

    # # Run the five round hacking minigame
    # result = test_computer.hack_computer()

    # if result:
    #     print(f"\nComputer {test_computer.computer_id} successfully hacked!")
    # else:
    #     print(f"\nComputer {test_computer.computer_id} hacking unsuccessful :(")
    
    # Starting game (needs instructions)
    print("Welcome to the Flee The Beast!\n\nYou have been trapped inside this building with a Beast on the loose!\n\nTo escape, you must find and hack 5 computers, and go back to the starting room.")
    print("\nYou have 10 minutes to escape the building before it blows up!\n\nThe Beast will move to a random room every minute, so be sure to avoid it!\n\nYou have 3 lives:\n - Every time you encounter the Beast, you lose a life\n - Every time you fail to hack the computer, you lose half a life\n - If you are out of lives, GAME OVER :(\n")
    print(player.display_location())

    while True:
        current_room = rooms[player.current_location]

        print("\nAvailable rooms to enter:")
        print(current_room.connections)

        choice = input("\nEnter a connected room number or Q to quit the game: ")
        print("-------------------------------------------------------")
        
        
        if choice.lower() == "q":
            print("GAME OVER.")
            break

        try:
            room_id = int(choice)
            move_success, computer_found = player.move_room(room_id, rooms, computers)
            
            if move_success:

                if computer_found:
                    
                    print("\nThere is a computer in this room!")

                    if computer_found.is_hacked:
                        print("\nYou have already hacked the computer in this room!")
                        
                    else:
                        while True:
                            hack_choice = input("\n Would you like to hack this computer? (Y/N): ").lower()
                    
                            if hack_choice == "y" or hack_choice == "n":
                                break
                            
                            print("\nInvalid choice. Please enter Y or N.")
                        
                        if hack_choice == "y":
                                result = computer_found.hack_computer()

                                if not result:
                                    player.take_damage(0.5)
                                    
                        if hack_choice == "n":
                                print("\nYou decided not to hack the computer.")

        except ValueError as error:
            print(error)

        # Display the player's location after each decision.
        print()
        print(player.display_location())


if __name__ == "__main__":
    main()
