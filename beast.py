import random 
class Beast:
    def __init__(self, room_names, excluded =("Starting Room",)):
# Rooms the beast is allowed to enter, minus the starting room
        self.valid_rooms = [r for r in room_names if r not in excluded]
        self.location = None
def move_rooms(self):
    """Teleports into a random room. Calls to this after the player makes a move"""
    self.location = random.choice(self.valid_rooms)
    return self.location

