def program(robot):
    target = (34, 139, 34)  # forest green
    colors = {
        "red": (255, 0, 0), "green": (0, 128, 0), "blue": (0, 0, 255),
        "yellow": (255, 255, 0), "cyan": (0, 255, 255), "purple": (128, 0, 128),
        "pink": (255, 192, 203), "orange": (255, 165, 0), "gray": (128, 128, 128),
        "grey": (128, 128, 128), "brown": (139, 69, 19), "black": (0, 0, 0),
        "white": (255, 255, 255), "olive": (128, 128, 0), "lime": (0, 255, 0),
        "teal": (0, 128, 128), "magenta": (255, 0, 255), "forest": (34, 139, 34),
    }

    def dist(o):
        for w in o.description.lower().split():
            if w in colors:
                return math.dist(colors[w], target)
        return float("inf")

    objs = robot.objects()
    blocks = [o for o in objs if o.category == "block"]
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    best = min(blocks, key=dist)
    robot.grasp(best)
    robot.place_on(bowl)
