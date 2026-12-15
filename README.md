#readme
1. 




2.




3. How to use our program:
    1. Install python3 if you don't have it already 
    2. Put the following game files under the same folder:(main.py, player.py, room.py, computer.py, beast.py, instructions.py, timer.py).
    3. Open the terminal, then naviagte to that folder
    4. In the terminal type python main.py, but if that doesn't work you could try 
    python3 main.py. 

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
(ask about import Timmer)



5. Contribution record
CSV file made 
    Just need to make some changes to my part of contribution
