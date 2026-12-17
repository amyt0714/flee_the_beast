import random 

class Beast:
    """ Initializes the Beast object & sets its attributes.

        Attributes:
            valid_rooms (list): Rooms the Beast is allowed to teleport into.
            location (int): The room the Beast is currently in (None until its first move)."""
    TAUNTS = {
        "near": [
            "It's close. Very close.",
            "You can almost feel its breath on your neck.",
            "Something is scratching at the walls nearby...",
            "You hear footsteps in the next room.",
        ],
    }
    def __init__(self, rooms, excluded =(0,)):
        """Sets up the Beast with the rooms it can teleport into.

        Primary author: Nicholas Charleston
        
        Techniques claimed:
        2. Optional parameters
        8. List comprehension

        Args:
            room_names: An iterable of every room name in the game
                
            excluded: A tuple of room names the Beast can never enter.
                Defaults to the Starting Room so the player is safe at the start.

        Returns:
            None
        """

# Rooms the beast is allowed to enter, minus the starting room
        self.valid_rooms = [room_id for room_id in rooms if room_id not in excluded]
        self.beast_location = None
        
    def move(self):
        """Teleports the beast into a random room. Calls to this after the player makes a move

        Should be called exactly once after every player move.
        
        Primary author: Nicholas Charleston

        Returns:
            The name of the room the Beast teleported into.
        """
        self.beast_location = random.choice(self.valid_rooms)
        return self.beast_location


    def alert(self, player_room, rooms, chance=0.5):
            """Called after a failed hack; the noise may draw the beast closer.

            Primary author: Eric Nguyen

            Args:
                player_room (int): The room ID the player is in.
                rooms (dict): All Room objects, keyed by room ID.
                chance (float): Probability (0-1) that the beast reacts.

            Returns:
                bool: True if the beast moved to or next to the player's room.

            Side Effects:
                May update beast_location.
            """
            if random.random() >= chance:
                return False

            targets = [player_room] + rooms[player_room].connections
            targets = [room for room in targets if room in self.valid_rooms]
            if not targets:
                return False

            self.beast_location = random.choice(targets)
            return True
    def hears_footsteps(self, player_room, rooms):
        """Check whether the Beast is in a room connected to the player's room.

        Primary author: Nicholas Charleston

        Args:
            player_room (int): The room ID the player is currently in.
            rooms (dict): All Room objects, keyed by room ID.

        Returns:
            bool: True if the Beast is in a connected room, otherwise False.
        """
        if not self:
            return False

        return self.beast_location in rooms[player_room].connections

    def taunt(self, event="near"):
        """Return a random taunt for the given event.

        Primary Authour: Nicholas Charleston

        Args:
            event (str): Which kind of taunt to use. Defaults to "near".

        Returns:
            str: A random taunt line for that event.
        """
        lines = self.TAUNTS.get(event, self.TAUNTS["near"])
        return random.choice(lines)

    def __repr__(self):
        """
        Primary author: Eric Nguyen
        
        Returns:
            str: A debug string showing where the beast is.
        """
        return f"Beast(location={self.beast_location})"

    def __bool__(self):
            """Report whether the beast has been placed on the map.

            Primary author: Eric Nguyen

            Returns:
                bool: True if the beast has a location, otherwise False.
            """
            return self.beast_location is not None

    def __str__(self):
            """Describe the beast's location in a player-friendly message.

            Primary author: Eric Nguyen
            
            Technique claimed: Magic method

            Returns:
                str: A sentence about whuch room the beast is in.
            """
            if not self:  
                return "The beast has not appeared yet."
            return f"The beast is lurking in Room {self.beast_location}."
