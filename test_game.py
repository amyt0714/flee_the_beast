from player import Player
from room import Room, build_room_map
from computer import Computer, place_computers

"""Automated test cases for Flee The Beast."""

# Case testing important game rules
def test_player_navigation():
    """Checks that the player can move to a room directly connected to their current room,
        not able to move to a room that is not directly connected to their current room,
        and checks if there is a computer found in the room they are in.
    """

    rooms = build_room_map()
    player = Player()
    computer_1 = Computer(1, 7)

    move_success, computer_found = player.move_room(2, rooms, [computer_1])

    assert move_success is True
    assert player.current_location == 2
    assert computer_found is None
    
    move_success, computer_found = player.move_room(5, rooms, [computer_1])
    
    assert move_success is False
    assert player.current_location == 2
    assert computer_found is None
    
    move_success, computer_found = player.move_room(7, rooms, [computer_1])

    assert move_success is True
    assert player.current_location == 7
    assert computer_found is computer_1

# Case testing important game rules
def test_player_lives_cannot_be_negative():
    """Checks that taking damage decreases lives and that lives cannot become negative."""

    player = Player()
    player.take_damage(1)

    assert player.player_lives == 2
    assert player.is_alive() is True

    player.take_damage(5)

    assert player.player_lives == 0
    assert player.is_alive() is False

# Ordinary test case testing computer placement algorithm
def test_place_computers_in_valid_rooms():
    """Checks that the five computers are placed in different, not connected rooms."""

    rooms = build_room_map()
    computers = place_computers(rooms, 5)
    computer_locations = [computer.computer_location for computer in computers]

    assert len(computers) == 5
    assert len(computer_locations) == len(set(computer_locations))
    assert 0 not in computer_locations

    for i in range(len(computer_locations)):
        for k in range(i + 1, len(computer_locations)):
            assert computer_locations[k] not in rooms[computer_locations[i]].connections


# Special test case testing computer placement algorithm
def test_place_computers_with_limited_rooms():
    """Checks that computer placement algorithm works with less available rooms."""

    rooms = {
        0: Room(0),
        1: Room(1)
        }

    rooms[0].add_connection(1)
    rooms[1].add_connection(0)
    computers = place_computers(rooms, 5)

    assert len(computers) == 1
    assert computers[0].computer_location == 1