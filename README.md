# Grader's Guide

## The Python version, approved dependencies, and any setup required

- **Python Version:** Python 3.14.3

- **Dependencies:** The game mostly uses Python's standard library, like random, re, and time. No additional modules are needed to run the game. For testing, pytest is required to run the automated tests.
To install pytest, run: pip install pytest

- **Setup:** [How to Run the Program](#how-to-run-the-program)

## Command to launch the game

From 'main.py', run 'python3 main.py'

More instructions can also be found in [How to Run the Program](#how-to-run-the-program)

## Short walkthrough demonstrating complete gameplay

1. The player begins in the starting room (0)
2. The player navigates the facility based on available room connections
3. Locate and hack computers through the time-based reaction minigame
4. Avoid the beast and preserve lives
5. Return to the starting room after hacking all 5 computers to escape before time runs out

## Core Capabilities 

- **Player navigation:** The player is allowed to move through connected rooms only, the game notfies player of invalid moves
- **Computer placement:** The computers are randomly placed in separate, nonconnected rooms to avoid clustering
- **Hacking:** The player can start the time-based hacking minigame when they encounter a computer
- **Beast movement:** The beast moves to a random room after the player makes a move. It may also move into the player's room after a failed hacking attempt
- **Taking damage:** The player loses 0.5 HP if they fail the hacking minigame, and loses 1 HP after a beast encounter
- **Game Timer:** Press “S” to display the time left during the game.

## Main Algorithm (need to include explanation and worked example)

- **File:** [computer.py](computer.py)

- **Function:** place_computers

The place_computers function is responsible for distributing the five computers throughout the game's room map while following the specific placement constraints, excessive clustering and distance from the start. This encourages players to explore different areas.

**Explanation:**
- Calculates the distance of each room from the starting room (Room 0).
- Excludes the starting room from computer placement.
- Limits the number of computers placed at each distance level.
- Prevents computers from being placed in directly connected rooms.
- Randomizes available room selections so computer locations are different for each game.

**Worked Example:**
For example, the algorithm needs to place five computers throughout the facility. It first creates a list of all available rooms, excluding Room 0, and randomly shuffles the list.

Next, it calculates the distance of each room from Room 0 based on the number of connections required to reach it. For example, a room that can be reached directly from Room 0 has a distance of 1, while a room that requires passing through another room has a distance of 2.

As the algorithm goes through the shuffled room list, it applies two placement constraints:

- Distance limit: No more than two computers can be placed at the same distance from Room 0. For example, if two computers have already been placed in rooms at distance 2, another room at distance 2 will be skipped.

- Connection restriction: A computer cannot be placed in a room directly connected to another computer's room. For example, if a computer is placed in Room 4, the algorithm skips any room directly connected to Room 4.

The algorithm continues checking rooms until five valid locations have been selected or no more valid locations are available. Finally, it creates a separate Computer object for each selected room and assigns each one a unique ID.

## Attribution record 
[Attribution record can be found here](#contribution-record)

## Where to find Testing Evidence
[Testing evidence can be found here](#testing-evidence)

## Known limitations and/or incomplete work

[This information can be found in section 4 of Testing Evidence](#4-known-test-failures-and-untested-limitations)

## Purpose of each file

- **main.py:**
This is the entry point of the whole game. It builds the room map, creates the player, computers, beast, and game timer, shows the instructions, and runs the main game loop. Each turn it takes the player's input (move, view status, or quit), moves the player, handles the hacking prompts, and checks the win and lose conditions. It also contains display_game_status(), which prints the player's location, lives, computers remaining, and time left.

- **player.py:**
Defines the Player class, which represents the player's state and actions. It also tracks the player's current room and remaining lives.
move_room() moves the player only to connected rooms and reports any computer in the new room, take_damage() reduces lives,
display_location(), display_health(), and is_alive() report the player's status, and can_escape() checks the win 
condition if all computers are hacked, player alive, and back in room 0.

- **room.py:**
Defines the Room class and the facility layout. Each Room stores its ID and a list of connected room IDs, and add_connection() links rooms.
build_room_map() creates the 16 rooms (the start room plus three branching paths) and connects them in both directions. It returns a dictionary keyed by room ID, which is what makes movement restrictions possible.

- **computer.py:**
Defines the Computer class and the placement algorithm. A Computer stores its ID, location, and hacked status, and runs the 5-round
reaction-time minigame of select_key(), select_delay_time(), start_hack(), check_key(), and hack_computer().
place_computers() randomly distributes the five computers across the map, limiting how many sit at the same distance from the start and avoiding adjacent rooms. This is the project's required original algorithm so that there won't be any sort of confusion or "unfairness."

- **beast.py:**
Defines the Beast class, the enemy. Tracks the beast's location and the rooms it can enter (all except the start room). move() teleports it to a random room after each player move. has_caught() checks whether it is in the same room with the player. give_player_damage() removes a life when it catches the player.
alert() lets a failed hack draw the beast closer.

- **timer.py:**
Contains the timing classes. Timer is the parent class, with start_timer(), time_left(), is_finished(), and format_time() (MM:SS).
GameTimer is the 10-minute countdown for the whole game. HackingTimer is the 3-second response window for the hacking minigame.

- **instructions.py:**
Holds display_instructions(), which prints the story, objective, controls, hacking rules, and warnings at the start of the game. It is kept separate so main.py stays focused on game codes.

## How to run the program:

    1. Open VS Code and open a new terminal

    2. Navigate to the main.py folder. In there will be the flee_the_beast game. 
    - BASH CODE: cd path/to/flee_the_beast/flee_the_beast or cd flee_the_beast if you're using windows

    3. Write the bash command "ls" to check if you're in the right files. 
    - In the folder should contain, main.py, player.py, room.py, computer.py, beast.py, timer.py, and instructions.py.

    4. Run the game by writing the bash command, "python main.py"
    - It would be "python3 main.py" if you're using windows

## How to use our program:
    1. Install python3 if you don't have it already 
    2. Put the following game files under the same folder:(main.py, player.py, room.py, computer.py, beast.py, instructions.py timer.py).
    3. Open the terminal, then navigate to that folder
    4. In the terminal type python main.py, but if that doesn't work you could try python3 main.py. 

    Game Start:
        The game will start by displaying the instructions of the game, followed by the game status, and your starting room. The timer starts as soon as the game begins which is when you leave the starting room. 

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
            

## Annotated bibliography

    References

    1. W3Schools. (n.d.). *Python random module.* https://www.w3schools.com/python/module_random.asp

    This website was used to understand Python's random module and its functions, specifically random.choice() and random.randint(). It helped with implementing randomized game mechanics, such as selecting rooms for the Beast's movement and generating random values during gameplay.

    2. Python Software Foundation. (n.d.). *random — Generate pseudo-random numbers.* Python documentation. https://docs.python.org/3/library/random.html

    This official Python documentation was used as another reference for the random module and its functions. It helped guide the implementation of randomized game mechanics, such as selecting rooms for the Beast's movement and generating random values during gameplay.

    3. Python Software Foundation. (n.d.). *time — Time access and conversions*. Python documentation. https://docs.python.org/3/library/time.html

    This source was used to understand time-related functions and create the timer class and computer hacking time limit. For example using time.monotonic() in the GameTimer object and computer.start_hack() and computer.check_key().

    4. Real Python. (n.d.). *Python sleep(): How to add time delays to your code.* https://realpython.com/python-sleep/

    This source was used to understand how to introduce time delays in our game and more about time.sleep(). It helped guide the implementation of timed events and delays in the computer hacking minigame, allowing the game to pause for some time before the key is revealed to the player.


## Contribution record
See [contributions.csv](contributions.csv)

## Testing Evidence

## 1. Test Setup

**Automated tests:** From the repository’s root directory, run “python -m pytest” or “python3 -m pytest” in the terminal. 

**Manual Testing:** Run main.py from the repository’s root directory to start the game.

## 2. Automated Test Case Inventory

1. **test_player_navigation:** This verifies that player navigation works as intended by checking if the player can move to a room connected to their current one, and cannot move to one that is not connected. Also verifies computer detection functionality when moving rooms.

2. **test_player_lives_cannot_be_negative:** This verifies that the player's health cannot become negative after taking damage and the functionality of the Player.take_damage and Player.is_alive methods.

3. **test_place_computers_in_valid_rooms:** This verifies that the computer placement algorithm places computers in separate rooms that are also not connected.

4. **test_place_computers_with_limited_rooms:** This verifies that the computer placement algorithm also works with fewer rooms. 

## 3. Manual Test Cases

**Test Case 1: Invalid Input and Recovery**

- **Starting Conditions:** Start a new game displaying the room selection menu. The player starts in room 0 and can choose between rooms 1, 2, or 3.

- **Inputs/Actions:** The player enters 7, 20, then 2. 

- **Expected Result:** The game rejects the invalid room entries and displays the room selection menu again. For room 7, it notifies the player that the room they’ve chosen is not connected to their current room. For room 20, it notifies the player that room 20 does not exist. For 2, the player is allowed to move to room 2.

- **Observed Result:** Pass: both invalid entries (7 and 20) notified the player that the room either does not exist or is not connected to their room, and the room selection menu was displayed again. The valid entry (2) moved the player to room 2. 

**Test Case 2: Complete Gameplay Cycle and Ending**

- **Starting Conditions:** Start a new game and choose a room to move to (1, 2, or 3). The player starts with 3 lives and has 5 computers to hack within 10 minutes. 

- **Inputs/Actions:** The player moves through the facility to find computers and avoid running into the beast. After hacking all computers, they will move back to the starting room (0).

- **Expected Result:** The player is notified when they find a computer and its hacked status. If it has not been hacked yet, the player can choose to start the hacking minigame. If the player fails the game, they lose 0.5 HP and can choose to try again. A beast encounter may also be triggered after a failed hack. If the player runs into the beast, they lose 1 HP. After the player has hacked all five computers, moved back to room 0, and still has health and time, they are able to escape. A congratulations message is displayed once the player escapes.

- **Observed Result:** Pass: The player was able to move through the connected rooms and computer detection worked as intended. Player also lost 0.5 HP and attracted the beast after a failed hacking attempt, losing another 1 HP. After hacking all 5 computers, the player was able to escape after returning to room 0, displaying a message that they have escaped the facility. 

## 4. Known Test Failures and Untested Limitations
All automated tests currently pass. The current test file focuses mostly on player navigation, player health, and computer placement. But, there are other game features that have not been directly tested by the automated tests, including:

- **Beast Encounters and Movement:** The beast's random movement, encounters with the player, and the effects of an encounter on player lives are not covered by the current automated tests.

- **Hacking Minigame:** The hacking process, including key generation, response accuracy, and the three-second time limit, has not been directly tested.

- **Game Timer:** The 10-minute game timer and the behavior when time expires have not been covered by the current automated tests.

- **Randomized Scenarios:** Although the computer placement tests verify important placement rules, they do not test every possible randomized gameplay scenario.