import random
import re
import time
from timer import HackingTimer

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
        self.hack_timer = HackingTimer()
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

    def start_hack(self, current_key, delay_time):
        """Starts the computer minigame.
        
        Primary author: Amy Tran
        
        Args:
            current_key (str): The randomly selected key the player must enter.
            delay_time (int): The number of seconds the player has to wait before showing the key.

        Side Effects:
            Displays the hacking key and starts the three-second response timer.
            Records the starting time of the player's hacking attempt.
        """
        
        print("The hacking key will appear soon... be ready to press it!")
        time.sleep(delay_time)
        print(f"\nYOU HAVE 3 SECONDS TO PRESS THIS KEY:     {current_key}")
        
        # Starts the hacking timer when the key shows up
        self.hack_timer.start_timer()
        self.hack_start_time = time.monotonic()
        

def place_computers(rooms, num_computers=5):
    """Randomly distribute computers throughout the facility under constraints like excessive clustering
    and distance from the start.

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
    
    distances = {0: 0}
    rooms_to_check = [0]
    
    while rooms_to_check:
        current_id = rooms_to_check.pop(0)
        
        for connected_id in rooms[current_id].connections:
            if connected_id not in distances:
                distances[connected_id] = distances[current_id] + 1
                rooms_to_check.append(connected_id)
    
    selected_rooms = []
    level_counts = {}

    for room_id in available_rooms:
        # Stops if all 5 computers have been placed.
        if len(selected_rooms) == num_computers:
            break
        
        level = distances[room_id]
        
        # Allows 2 computers at each level max
        if level_counts.get(level, 0) >= 2:
            continue
        
        # Check whether the room is connected to another computer's room.
        is_connected = False

        for room in selected_rooms:
            if room_id in rooms[room].connections or room in rooms[room_id].connections:
                is_connected = True
                break

        if not is_connected:
            selected_rooms.append(room_id)
            # Tracks computers at each distance level
            level_counts[level] = level_counts.get(level, 0) + 1
            
    computers = []
    computer_id = 1

    for room_id in selected_rooms:
        computer = Computer(computer_id, room_id)
        computers.append(computer)
        computer_id += 1

    return computers

