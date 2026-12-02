import time

class Timer:
    """Parent class representing a general game timer."""
    
    def __init__(self, seconds):
        """Initialize a timer with the specified seconds.
                
        Primary author: Amy Tran
        
        Args: 
            seconds (int): # of seconds the timer will countdown from.
            
        Side Effects:
            Stores the timer seconds and initializes its start time.
        """
        self.seconds = seconds
        self.start_time = None
        
    def start_timer(self, seconds):
        """Starts the timer.
        
        Primary author: Amy Tran
        
        Args: 
            seconds (int): # of seconds the timer will countdown from.
            
        Side Effects:
            Records the timer's starting time.
        """
        
        self.start_time = time.monotonic()
    
    def time_left(self):
        """Calculate the number of seconds remaining.
        
        Primary author: Amy Tran

        Returns:
            int: remaining seconds that are rounded up.
        """
        
        if self.start_time is None:
            return self.seconds

        remaining = self.seconds - (time.monotonic() - self.start_time)

        if remaining > 0:
            return round(remaining)
        return 0
    
    def is_finished(self):
        """Checks if the timer is up.
        
        Primary author: Amy Tran

        Returns:
            bool: True if the timer is over, otherwise False.
        """
        if self.time_left() == 0:
            return True
        return False
    
    def format_time(self):
        """Format the remaining time in minutes and seconds.

        Primary author: Amy Tran

        Returns:
            str: A formatted string that displays the remaining time in MM:SS format.
        """
        remaining = self.time_left()

        minutes = remaining // 60
        seconds = remaining % 60

        return f"{minutes:02d}:{seconds:02d}"
    
class GameTimer(Timer):
    """Manages the overall 10-minute game countdown."""

    def __init__(self):
        """Initializes the overall game timer.
        
        Primary author: Amy Tran
        
        Technique claimed: super()
        
        Side Effects:
            Initializes a 600-second game timer.
        """
        super().__init__(600)
        
    def check_time(self, player_requested=False):
        """Display the remaining time when requested by the player.
        
        Primary author: Amy Tran
    
        Techniques claimed: Optional parameters and keyword arguments.
    
        Args:
            player_requested (bool): Whether the player wants to check the remaining time.
            It defaults to False.
    
            Returns:
                str or None: Remaining time in MM:SS format if requested.
                Otherwise, returns None.
            """
        if player_requested:
            return self.display_time()
        return None

class BeastTimer(Timer):
    """Manages the timing of the beast's movements every minute."""

    def __init__(self):
        """Initialize the beast movement timer.

        Primary author: Amy Tran

        Side Effects:
            Initializes a 60-second movement timer.
        """
        super().__init__(60)
        
    def should_move(self):
        """Check whether the beast should move.
        
        Primary author: Amy Tran

        Returns:
            bool: True if the beast should move, otherwise False.
    
        Side Effects:
            Restarts the movement timer when it ends.
        """
        if self.is_finished():
            self.start_timer()
            return True
        return False
    
class HackingTimer(GameTimer):
    """Manages the 3 second hacking response countdown timer."""

    def __init__(self):
        """Initializes the hacking timer.
        
        Primary author: Amy Tran

        Side Effects:
            Initializes a three-second timer.
        """
        super().__init__(3)
