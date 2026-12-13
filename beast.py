import random 

class Beast:
    def __init__(self, rooms, excluded =(0,)):
# Rooms the beast is allowed to enter, minus the starting room
        self.valid_rooms = [room_id for room_id in rooms if room_id not in excluded]
        self.beast_location = None
        
    def move(self):
        """Teleports into a random room. Calls to this after the player makes a move"""
        self.beast_location = random.choice(self.valid_rooms)
        return self.beast_location
    
    def has_caught(self,player_room):
        # If the Beasts location is the same as the palyer then, player losses 1 health
        pass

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

    def __repr__(self):
        """
        Returns:
            str: A debug string showing where the beast is.
        """
        return f"Beast(location={self.beast_location})"


