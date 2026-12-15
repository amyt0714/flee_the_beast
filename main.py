from player import Player
from room import build_room_map
from computer import place_computers
from beast import Beast
import instructions
from timer import GameTimer

def display_game_status(player, computers, required_computers, game_timer):
    """Displays the player's current game progress/status.

    Shows the player's current location,
    # of remaining lives,
    # of computers remaining,
    and the time remaining in the game.

    Primary author: Amy Tran

    Args:
        player (Player): The player object containing the player's current location and remaining lives.
        computers (list): A list of Computer objects placed throughout the game rooms.
        required_computers (set): A set of computer IDs that must be hacked to complete the game.
        game_timer (Timer): The game timer used to determine the remaining time.

    Side Effects:
        Prints the player's current game status and progress to the console.
    """

    hacked_computers = {
        computer.computer_id
        for computer in computers
        if computer.is_hacked
    }

    remaining_computers = required_computers - hacked_computers
    
    print("GAME STATUS")
    print(f"Current Location:        Room {player.current_location}")
    print(f"Lives Remaining:         {player.player_lives}")
    print(f"Computers Remaining:     {len(remaining_computers)} / {len(required_computers)}")
    print(f"Time Remaining:          {game_timer.format_time()}")
    print("--------------------------------------------------------------------------\n")

def main():
    """Runs the whole game."""
    
    rooms = build_room_map()
    player = Player()
    game_timer = GameTimer()

    # Places computers throughout the map
    computers = place_computers(rooms)

    beast = Beast(rooms)

    # computers IDs that need to be hacked
    required_computers = {computer.computer_id for computer in computers}
    
    # Displays computer locations for testing WILL DELETE LATER
    print("\nComputers placed:")
    for computer in computers:
        print(f"Computer {computer.computer_id}: Room {computer.computer_location}")
    
    # Starting game
    instructions.display_instructions()
    display_game_status(player, computers, required_computers, game_timer)
    print(player.display_location())
    print(player.display_health())
    game_timer.start_timer()

    while True:

        if game_timer.is_finished():
            print("\nYou have run out of time. GAME OVER!")
            break

        current_room = rooms[player.current_location]

        print(f"\nConnected Rooms: {current_room.connections}")

        choice = input("\nEnter a connected room number, S to view game status, or Q to quit the game: ")
        print("--------------------------------------------------------------------------")
        
        # Ends the game if player enters q
        if choice.lower() == "q":
            print("GAME OVER.")
            break
        
        # Displays game status if player enters s
        if choice.lower() == "s":
            display_game_status(player, computers, required_computers, game_timer)
            continue
        
        if not choice.isdigit():
            print("\nInvalid input! Please enter a room number or Q to quit.")
            continue
        
        try:
            room_id = int(choice)
            move_success, computer_found = player.move_room(room_id, rooms, computers)
            
            if move_success:

                beast.move()
                player.check_beast_encounter(beast)

                if not player.is_alive():
                    print("\nYou have ran out of lives. GAME OVER!")
                    break
                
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
                            
                            # Player can retry hacking if they fail
                            while True:
                                result = computer_found.hack_computer()
                                
                                if result:
                                    print(f"\nComputer {computer_found.computer_id} successfully hacked!")
                                    print("\n--------------------------------------------------------------------------")
                                    break
                                    
                                else:
                                    player.take_damage(0.5)
                                    print(f"\nComputer {computer_found.computer_id} hacking unsuccessful :(")
                                    print("\n--------------------------------------------------------------------------")
                                    
                                    beast.alert(player.current_location, rooms)
                                    player.check_beast_encounter(beast)
                                    
                                    if not player.is_alive():
                                        print("\nYou have ran out of lives. GAME OVER!")
                                        break
                                    
                                    while True:
                                        retry_choice = input("\n Would you like to try hacking this computer again? (Y/N): ").lower()
                                        
                                        if retry_choice == "y" or retry_choice == "n":
                                            break

                                        print("\nInvalid choice. Please enter Y or N.")

                                    if retry_choice == "n":
                                        print("\nYou decided to give up on this computer.")
                                        break
                                    
                        if hack_choice == "n":
                                print("\nYou decided not to hack the computer.")

                # check if player still has time
                if game_timer.is_finished():
                    print("\nYou have run out of time. GAME OVER!")
                    break

                # check if the player can escape after hacking 5 computers
                if player.can_escape(computers, required_computers):
                    print("\nCongrats! You have successfully escaped the facility!")
                    break
                
                if not player.is_alive():
                    break

        except ValueError as error:
            print(error)

        # Display the player's location and health after each decision.
        print()
        print(player.display_location())
        print(player.display_health())


if __name__ == "__main__":
    main()
