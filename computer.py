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
            int: A random delay time between 3-10 seconds.
        """
        self.delay_time = random.randint(3, 10)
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
        print(f"\nStarting an attempt to hack computer {self.computer_id}...")
        print("\nThe hacking key will appear soon... be ready to enter it!")
        time.sleep(delay_time)
        print(f"\nYOU HAVE 3 SECONDS TO PRESS THIS KEY:   {current_key}")
        
        # Starts the hacking timer when the key shows up
        self.hack_timer.start_timer()
        self.hack_start_time = time.monotonic()
        
    def check_key(self, pressed_key, current_key):
        """Checks if the pressed key is the correct one and if it was entered within the time limit.
        
        Primary Author: Amy Tran
        
        Args:
            pressed_key (str): The key entered by the player.
            current_key (str): The correct randomly selected key.

        Returns:
            bool: True if the correct key was entered before three seconds pass, otherwise False.
        """
        
        response_time = time.monotonic() - self.hack_start_time
        
        if response_time > 3:
            print("You did not enter the key in time! Hacking failed.\n\nYou lost half a life!")
            return False
        
        if pressed_key.lower() == current_key:
            print("\nYou have entered the correct key!")
            return True
        
        print("\nYou have entered the incorrect key! Hacking failed.\n\nYou lost half a life!") 
        return False
    # Still need to incorporate the player lives to decrease in this
    
    def hack_computer(self):
        """Runs the computer minigame with 5 rounds.
        
        Primary author: Amy Tran
        
        Returns:
            bool: True if the player successfully completes all five rounds, otherwise False.

        Side Effects:
            Displays the hacking minigame in the console,
            stores player's input,
            and updates the computer's is_hacked attribute when all five attempts are successful.
        """
        # If computer is already hacked, cannot be hacked again
        if self.is_hacked:
            print("\nThis computer has already been hacked!")
            return True
        
        for round_number in range(5):
            print(f"\n------------ HACKING ATTEMPT {round_number+1}/5 ------------")
            
            current_key = self.select_key()
            delay_time = self.select_delay_time()
            
            # Starts a minigame round
            self.start_hack(current_key, delay_time)
            
            # Gets, strips, and stores the player's response
            self.pressed_key = input("\nEnter key: ").strip()
            
            if not self.check_key(self.pressed_key, current_key):
                print("\nHacking attempt unsuccessful!")
                return False
        
        # If all five rounds were successful    
        self.is_hacked = True
        print("\nAll five attempts completed successfully!")
        print("\n------------------------------------------")
        return True
            
        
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

