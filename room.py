class Room:
    """Represents a room in the game."""
    
    def __init__(self, room_id):
        """Initializes a room with a name, room_id, and the previous_room_id.
        
        Args:
            name (str): Room name.
            room_id (int): Unique identifier for the room.
            previous_room_id (int or None): ID of the room directly before this room.
        """
        self.room_id = room_id
        self.connections = []
        
    def add_connection(self, other_room_id):
        """Connect this room to another room.

        Primary author: Amy Tran

        Args:
            other_room_id (int): ID of the room to connect.
        
        Side Effects:
            Adds the room ID to the connections list if it is not there already.
        """
        if other_room_id not in self.connections:
            self.connections.append(other_room_id)

def build_room_map():
    """Create all rooms and establish their connections.

    Primary author: Amy Tran

    Returns:
        dict: All the room objects, organized by room ID.
    """
    rooms = {}

    #Create the starting room (0) and room 1 to room 15.
    for room_id in range(16):
        rooms[room_id] = Room(room_id)

    #Creates the connections from the room layout.
    connections = [
        (0, 1), (0, 2), (0, 3),
        (1, 4), (1, 5),
        (2, 6), (2, 7),
        (3, 8), (3, 9),
        (4, 10), (5, 11),
        (6, 12), (7, 13),
        (8, 14), (9, 15)
    ]

    #Establish connections in both directions.
    for room_before, room_after in connections:
        rooms[room_before].add_connection(room_after)
        rooms[room_after].add_connection(room_before)
        
    return rooms
