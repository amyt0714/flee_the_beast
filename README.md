1. 
main.py:
This is the entry point of the whole game. It builds the room map, creates the player, computers, beast, and game timer, shows the instructions, and runs the main game loop. Each turn it takes the player's input (move, view status, or quit), moves the player, handles the hacking prompts, and checks the win and lose conditions. It also contains display_game_status(), which prints the player's location, lives, computers remaining, and time left.

player.py:
Defines the Player class, which represents the player's state and actions. It also tracks the player's current room and remaining lives.
move_room() moves the player only to connected rooms and reports any computer in the new room, take_damage() reduces lives,
display_location(), display_health(), and is_alive() report the player's status, and can_escape() checks the win 
condition if all computers are hacked, player alive, and back in room 0.

room.py:
Defines the Room class and the facility layout. Each Room stores its ID and a list of connected room IDs, and add_connection() links rooms.
build_room_map() creates the 16 rooms (the start room plus three branching paths) and connects them in both directions. It returns a dictionary keyed by room ID, which is what makes movement restrictions possible.

computer.py:
Defines the Computer class and the placement algorithm. A Computer stores its ID, location, and hacked status, and runs the 5-round
reaction-time minigame of select_key(), select_delay_time(), start_hack(), check_key(), and hack_computer().
place_computers() randomly distributes the five computers across the map, limiting how many sit at the same distance from the start and avoiding adjacent rooms. This is the project's required original algorithm so that there won't be any sort of confusion or "unfairness."

beast.py:
Defines the Beast class, the enemy. Tracks the beast's location and the rooms it can enter (all except the start room). move() teleports it to a random room after each player move. has_caught() checks whether it is in the same room with the player. give_player_damage() removes a life when it catches the player.
alert() lets a failed hack draw the beast closer.

timer.py:
Contains the timing classes. Timer is the parent class, with start_timer(), time_left(), is_finished(), and format_time() (MM:SS).
GameTimer is the 10-minute countdown for the whole game. HackingTimer is the 3-second response window for the hacking minigame.

instructions.py:
Holds display_instructions(), which prints the story, objective, controls, hacking rules, and warnings at the start of the game. It is kept separate so main.py stays focused on game codes.

Running the Program:

1. Open VS Code and open a new terminal

2. Navigate to the main.py folder. In there will be the flee_the_beast game. 
    - BASH CODE: cd path/to/flee_the_beast/flee_the_beast or cd flee_the_beast if you're using windows

3. Write the bash command "ls" to check if you're in the right files. 
    - In the folder should contain, main.py, player.py, room.py, computer.py, beast.py, timer.py, and instructions.py.

4. Run the game by writing the bash command, "python main.py"
    - It would be "python3 main.py" if you're using windows