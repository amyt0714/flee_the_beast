from player import Player
from room import build_room_map

def main():
    """Test running a basic room navigation test.

    Primary author: Amy Tran

    Side Effects:
        Displays room information and accepts player input.
    """
    rooms = build_room_map()
    player = Player()

    print("Welcome to the Flee The Beast!")
    print(player.display_location())

    while True:
        current_room = rooms[player.current_location]

        print("\nAvailable rooms to enter:")
        print(current_room.connections)

        choice = input("\nEnter a connected room number or Q to quit the game: ")

        if choice.lower() == "q":
            print("GAME OVER.")
            break

        try:
            room_id = int(choice)
            player.move_room(room_id, rooms)

        except ValueError as error:
            print(error)

        # Display the player's location after each decision.
        print()
        print(player.display_location())


if __name__ == "__main__":
    main()
