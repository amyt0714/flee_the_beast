1. Purpose of each file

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

2. How to run the program:

    1. Open VS Code and open a new terminal

    2. Navigate to the main.py folder. In there will be the flee_the_beast game. 
    - BASH CODE: cd path/to/flee_the_beast/flee_the_beast or cd flee_the_beast if you're using windows

    3. Write the bash command "ls" to check if you're in the right files. 
    - In the folder should contain, main.py, player.py, room.py, computer.py, beast.py, timer.py, and instructions.py.

    4. Run the game by writing the bash command, "python main.py"
    - It would be "python3 main.py" if you're using windows

3. How to use our program:
    1. Install python3 if you don't have it already 
    2. Put the following game files under the same folder:(main.py, player.py, room.py, computer.py, beast.py, instructions.py timer.py).
    3. Open the terminal, then navigate to that folder
    4. In the terminal type python main.py, but if that doesn't work you could try python3 main.py. 

    Game Start:
        The game will start by displaying the instructions of the game, followed by the game status, and your starting room. The timmer starts as soon as the game begins which is when you leave the starting room. 

    Controls:
        Each turn, the game lists the room that you are able to travel too also known as "the connecting room". These are the only rooms that you are able to walk into from the position that you are currently at. Then it asks for an input: you can either pick one of the 2 avaliable rooms to enter, press the key (S) to show ur current game status, or the key (Q) to Quit the game. Both upper and lower case works, so no need to be case sensative. Picking a room that isn't curently available to you will produce an error message. 

    Hacking a computer:
        Some rooms contain a computer. When you enter one, the game says "There is a computer in this room!" and asks whether you want to hack it. You can either type (Y) for yes or (N) for No, if you decide to hack the computer, it will tell you to prepare yourself to press the correct key that it desplays, you need to be careful in making sure that you press the correct key because, failing to hack a computer results in it taking .5 of the players health, and the beast is alerted to your location. The game then asks if you want to try again (Y or N). Typing (N) makes you give up on that computer for now.

    The Beast:
        The beast is able to move every time you move to a new room. If it catches you, you lose lives. If you fail to hack a computer, it alerts the beast of your current location, so constantly messing up on hacking is dangerous.
    
    Reading the Output:
        After moving the game prints your location and health. Typing S prints the full status:
        GAME STATUS
            Current Location:        Room 5
            Lives Remaining:         1.5
            Computers Remaining:     1 / 5
            Time Remaining:          02:42
            -------------------------------
        Current Location: The room you are in right now
        Lives Remaining: How many lives you have left. It can show a half (like 1.5) because a failed hack costs 0.5. At 0 you lose
        Computers Remaining: Computers still to hack, out of the total needed to escape
        Time Remaining: Time left before the game ends.

        Wining & Losing:
            To win and beat the game you have to sucessfully you need to hack all of the computers. Then the game will print "Congrats! You have successfully escaped the facility!"

        Lose:
            To lose the game your lives must reach zero ("You have ran out of lives. GAME OVER!") or the timer reaches zero ("You have run out of time. GAME OVER!").

        Quit:
            You have the option to leave the game early by typing (Q) it'll end the game immediately ("GAME OVER.").
            

4. Annotated bibliography

    References

    1. W3Schools. (n.d.). *Python random module.* https://www.w3schools.com/python/module_random.asp

    This website was used to understand Python's random module and its functions, specifically random.choice() and random.randint(). It helped with implementing randomized game mechanics, such as selecting rooms for the Beast's movement and generating random values during gameplay.

    2. Python Software Foundation. (n.d.). *random — Generate pseudo-random numbers.* Python documentation. https://docs.python.org/3/library/random.html

    This official Python documentation was used as another reference for the random module and its functions. It helped guide the implementation of randomized game mechanics, such as selecting rooms for the Beast's movement and generating random values during gameplay.

    3. Python Software Foundation. (n.d.). *time — Time access and conversions*. Python documentation. https://docs.python.org/3/library/time.html

    This source was used to understand time-related functions and create the timer class and computer hacking time limit. For example using time.monotonic() in the GameTimer object and computer.start_hack() and computer.check_key().

    4. Real Python. (n.d.). *Python sleep(): How to add time delays to your code.* https://realpython.com/python-sleep/

    This source was used to understand how to introduce time delays in our game and more about time.sleep(). It helped guide the implementation of timed events and delays in the computer hacking minigame, allowing the game to pause for some time before the key is revealed to the player.


5. Contribution record
CSV file link: https://docs.google.com/spreadsheets/d/1zzAngJST9UZAXjE6crH7qr6vtkV9_LM437mmkz47sGA/edit?usp=sharing
