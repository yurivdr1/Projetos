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
