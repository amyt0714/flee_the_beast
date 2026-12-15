## docstring format, will delete later:
"""Description here

        Primary Author:
            Author here

        Techniques claimed:
            Techniques here
        
        Args:
            args here

        Returns:
            returns here

        Side Effects:
            side effects here
        """


class Player:
    """Player class representing the player in Flee the Beast."""


    def __init__(self, starting_location=0):
        """Initialize the player and their attributes.

        Primary Author:
            Lesli Carrasco-Merino
        
        Args:
            starting_location: identifies the room the player is currently in (player starts in Room 0)

        Side Effects:
            Starts player lives at 3
            Player's starting_location is set to 0
        """

        self.current_location = starting_location
        self.player_lives = 3


    def take_damage(self, damage_amount):
        """Update the player's lives after they take damage

        Primary Author:
            Lesli Carrasco-Merino
        
        Args:
            damage_amount (int): the amount of damage the player has taken

        Side Effects:
            Updates the player's remaining lives
            Prevents player lives from becoming negative
        """

        self.player_lives = max(0, self.player_lives - damage_amount)


    def check_beast_encounter(self, beast):
        # intended to work with Beast class object, still WIP
        """Checks whether the beast and player are in the same room.

        Primary Author:
            Lesli Carrasco-Merino
        
        Args:
            beast (Beast): Beast object

        Side Effects:
            One life will be taken from the player_lives if they encounter the beast

        Returns:
            Bool: True if there is a beast encounter, False otherwise
        """

        if self.current_location == beast.beast_location and self.is_alive():
            print("You have run into the beast! You have lost 1 life.")
            self.take_damage(1)
            return True
        else:
            return False


    def move_room(self, room_id, rooms, computers):
        """Moves the player to a different room if the selected room is connected to their current room.
           Also checks if there is a computer in the player's new room.

        Primary Author:
            Lesli Carrasco-Merino
        
        Args:
            room_id: room identifer for the room the player wants to move to
            rooms (dict): Dictionary containing all Room objects.
            computers (list): Computer objects assigned to different rooms

        Returns:
            tuple with bool to indicate whether player moved rooms and a computer if it was found, None
            if there is no computer

        Side Effects:
            Updates player_location if the selected room is connected to player's current room
            Notifies the player if there is a computer in the room they moved to
        """
        
        # gets the player's current room
        current_room = rooms[self.current_location]
        # check if the selected new_room is connected to player's current room
        if room_id not in rooms:
            print("\nThat room does not exist.")
            return False, None

        # if room is connected to current one, update player_location
        elif room_id in current_room.connections:
            self.current_location = room_id
            print(f"\nYou moved successfully to Room {self.current_location}.")
            
        # once player moves to a new room, check for a computer
            for computer in computers:
                if self.current_location == computer.computer_location:
                    return True, computer
            return True, None

        else:
            print("That room is not connected to your current room.")
            return False, None
            

    def display_location(self):
        """Displays the player's current location.

        Primary author: Amy Tran

        Returns:
            str: Formatted string showing the player's current room.
        """
        return f"You are currently in Room {self.current_location}."

    def display_health(self):
        """Displays the player's current health.
        
                Primary author: Lesli Carrasco-Merino

                Technique claimed: f-strings containing expressions
        
                Returns:
                    str: Formatted string showing the player's current health count.
                """
        return f"You currently have {self.player_lives} HP."

    def is_alive(self):
        """Checks if the player is alive (Lives must be greater than 0).
        
           Primary author: Lesli Carrasco-Merino
           
           Returns: Bool, True if player is alive, False otherwise"""

        if self.player_lives > 0:
            return True
        else:
            return False

    def can_escape(self, computers, required_computers):
        """Check whether the player can escape the facility based on these conditions: they have hacked all 5 computers,
           are still alive, and they have returned to the starting room,

        Primary Author:
            Lesli Carrasco-Merino

        Techniques claimed:
            Set operations (difference)
        
        Args:
            computers (list): Computer objects assigned to different rooms from place_computers()
            required_computers (set): set of computer ids that need to be hacked to escape (created in main.py)

        Returns:
            bool: return True if all conditions for escape are met, False otherwise
        """
        hacked_computers = {computer.computer_id for computer in computers if computer.is_hacked}

        computers_left = required_computers - hacked_computers

        if not computers_left and self.current_location == 0 and self.is_alive():
            return True 
        return False