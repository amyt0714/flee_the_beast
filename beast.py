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
