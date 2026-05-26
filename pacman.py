def eat_ghost(power_pellet_active, touching_ghost):
    """
    Determines if Pac-Man is able to eat a ghost.
    Returns True only if Pac-Man has a power pellet active AND is touching a ghost.
    """
    return power_pellet_active and touching_ghost


def score(touching_power_pellet, touching_dot):
    """
    Determines if Pac-Man scored.
    Returns True if Pac-Man is touching a power pellet OR a dot.
    """
    return touching_power_pellet or touching_dot


def lose(power_pellet_active, touching_ghost):
    """
    Determines if Pac-Man loses.
    Returns True if Pac-Man is touching a ghost AND does NOT have a power pellet active.
    """
    return touching_ghost and not power_pellet_active


def win(eaten_all_dots, power_pellet_active, touching_ghost):
    """
    Determines if Pac-Man wins.
    Returns True if Pac-Man has eaten all dots AND has not lost.
    """
    return eaten_all_dots and not lose(power_pellet_active, touching_ghost)


# Test cases
if __name__ == "__main__":
    # eat_ghost tests
    print("eat_ghost(False, True):", eat_ghost(False, True))  # False
    print("eat_ghost(True, True):", eat_ghost(True, True))   # True
    print("eat_ghost(True, False):", eat_ghost(True, False)) # False
    
    # score tests
    print("\nscore(True, True):", score(True, True))   # True
    print("score(True, False):", score(True, False))  # True
    print("score(False, True):", score(False, True))  # True
    print("score(False, False):", score(False, False)) # False
    
    # lose tests
    print("\nlose(False, True):", lose(False, True))   # True
    print("lose(True, True):", lose(True, True))     # False
    print("lose(False, False):", lose(False, False)) # False
    
    # win tests
    print("\nwin(False, True, False):", win(False, True, False))  # False
    print("win(True, True, False):", win(True, True, False))    # True
    print("win(True, False, True):", win(True, False, True))    # False
