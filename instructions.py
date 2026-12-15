def display_instructions():
    """Displays the introduction and instructions for Flee The Beast.

    Primary author: Amy Tran

    Side Effects:
        Prints the game introduction and instructions.
    """

    print("---------------------------------------------------------------------------")
    print("Welcome to Flee The Beast!")

    print("\nYou have been trapped inside this building with a dangerous Beast on the loose!")
    print("The building is set to explode, and you must find a way out before time runs out. Can you escape?")
    
    print("\nOBJECTIVE:")
    print("- Find and successfully hack all 5 computers scattered throughout the building.")
    print("- Once all 5 computers are hacked, return to the starting room (room 0) to escape.")
    
    print("\nHOW TO PLAY:")
    print("- Enter the number of a connected room to move around.")
    print("- When you find a computer, choose Y to hack it or N to leave it for later.")
    print("- Each computer requires you to complete a 5-round hacking minigame.")
    print("- Enter S at any time to check the game status.")
    print("- Enter Q at any time to quit the game.")
    
    print("\nCOMPUTER HACKING RULES:")
    print("- Each computer requires you to complete 5 rounds; You must successfully complete all 5 rounds to hack the computer.")
    print("- A random letter or number will appear during each round.")
    print("- You have ONLY 3 SECONDS to enter the correct key.")
    print("- If you enter the wrong key or run out of time, that round is unsuccessful and you fail to hack the computer.")
    print("- You can choose to retry hacking the computer, but be careful not to run out of lives!")

    print("\nWATCH OUT!")
    print("- The Beast moves to a random room every time you move.")
    print("- If you encounter the Beast, you lose 1 life.")
    print("- Failing to hack a computer costs you half a life.")

    print("\nLIVES AND TIME:")
    print("- You start with 3 lives.")
    print("- You have 10 MINUTES to hack all 5 computers and escape.")
    print("- If your lives reach 0 or time runs out, GAME OVER :(")
    
    print("\nGOOD LUCK!")

    print("\n---------------------------------------------------------------------------")
