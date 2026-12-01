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


    def __init__(self, player_location):
        """Initialize the player and their attributes.

        Primary Author:
            Lesli Carrasco-Merino
        
        Args:
            player_location: identifies the room the player is currently in

        Side Effects:
            Starts player lives at 3
        """

        self.player_location = player_location
        self.player_lives = 3


    def take_damage(self, damage_amount):
        """Update the player's lives after they take damage

        Primary Author:
            Lesli Carrasco-Merino
        
        Args:
            damage_amount (int): the amount of damage the player has taken

        Side Effects:
            Updates the player's remaining lives
        """

        updated_player_lives = self.player_lives - damage_amount
        self.player_lives = updated_player_lives


    def check_beast_encounter(self, beast):
        # intended to work with Beast class object, still WIP
        """Checks whether the beast and player are in the same room.

        Primary Author:
            Lesli Carrasco-Merino
        
        Args:
            beast (Beast): Beast object

        Side Effects:
            One life will be taken from the player_lives if they encounter the beast
        """
        beast_location = beast.beast_location

        if self.player_location == beast_location:
            self.take_damage(1)


    def move_player_room(self, room_id):
        """Moves the player to a different room if the selected room is connected to their current room.

        Primary Author:
            Lesli Carrasco-Merino
        
        Args:
            room_id: room identifer for the room the player wants to move to

        Side Effects:
            Updates player_location if the selected room is connected to player's current room
        """
        # intended to work with Room class, still WIP
        new_room = room_id

        # check if the selected new_room is connected to player's current room

        # if room is connected to current one, update player_location

        # if requested room is not connected to current one, do not change player location
        
        ### if new_room ...:
