def display_instructions():
    """Displays the introduction and instructions for Flee The Beast.

    Side Effects:
        Prints the game introduction and instructions.
    """

    print("--------------------------------------------------------------------------")
    print("Welcome to Flee The Beast!")

    print("\nYou have been trapped inside this building with a Beast on the loose!")
    print("\nTo escape, you must find and hack 5 computers, and go back to the starting room.")

    print("\nYou have 10 minutes to escape the building before it blows up!")
    print("\nThe Beast will move to a random room every time you move, so be sure to avoid it!")

    print("\nYou have 3 lives:")
    print(" - Every time you encounter the Beast, you lose a life")
    print(" - Every time you fail to hack the computer, you lose half a life")
    print(" - If you are out of lives, GAME OVER :(")

    print("--------------------------------------------------------------------------")