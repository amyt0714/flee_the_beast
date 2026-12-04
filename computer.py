import random
import re

class Computer:
    """Represent a computer in the current game that the player needs to hack."""

    def __init__(self, computer_id, computer_location):
        """Initialize a computer and its attributes.

        Primary author: Eric Nguyen

        Args:
            computer_id (int): Unique identifier for the computer
            computer_location (int): The room id where the computer is located

        Side Effects:
            Initializes the computer as not hacked and sets the hacking time limit to three seconds.
        """
        self.computer_id = computer_id
        self.computer_location = computer_location
        self.is_hacked = False
        self.hack_timer = 3
        self.delay_time = 0
        self.pressed_key = None
        self.hack_start_time = None

    def select_key(self):
        """Randomly select a number or lowercase letter for the player.

        Primary author: Eric Nguyen
        Techniques claimed: regular expression

        Returns:
            str: A randomly selected digit or lowercase letter.
        """
        
        pattern = r"[0-9a-z]"
        available_keys = re.findall(pattern, "0123456789abcdefghijklmnopqrstuvwxyz")
        current_key = random.choice(available_keys)

        return current_key
    
    def select_delay_time(self):
        """Select a random delay before displaying the hacking key.

        Primary author: Amy Tran

        Returns:
            int: A random delay time between 1-10 seconds.
        """
        self.delay_time = random.randint(1, 10)
        return self.delay_time
    

def place_computers(rooms, num_computers=5):
    """Randomly distribute computers throughout the facility.

    Primary author: Amy Tran

    Args:
        rooms (dict): A dictionary containing all Room objects.
        num_computers (int): # of computers to place.

    Returns:
        list: Computer objects assigned to different rooms.
    """
    
    available_rooms = [room_id for room_id in rooms.keys() if room_id != 0]
    # Checks if all room ids are in available_rooms will delete later
    print(available_rooms)
    
    random.shuffle(available_rooms)
    # Checks if the room ids in available_rooms are shuffled will delete later
    print(available_rooms)

    selected_rooms = []

    for room_id in available_rooms:
        # Stops if all 5 computers have been placed.
        if len(selected_rooms) == num_computers:
            break

        # Check whether the room is connected to another computer's room.
        is_connected = False

        for room in selected_rooms:
            if room_id in rooms[room].connections:
                is_connected = True
                break

        if not is_connected:
            selected_rooms.append(room_id)
        
    computers = []
    computer_id = 1

    for room_id in selected_rooms:
        computer = Computer(computer_id, room_id)
        computers.append(computer)
        computer_id += 1

    return computers

