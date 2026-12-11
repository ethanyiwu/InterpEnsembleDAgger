def program(robot):
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "yellow" in o.description.lower())
    palette = {
        "red": (220, 40, 40), "orange": (255, 140, 0), "yellow": (240, 220, 40),
        "green": (40, 160, 60), "blue": (40, 90, 220), "purple": (130, 50, 170),
        "pink": (240, 130, 180), "cyan": (0, 200, 220), "teal": (0, 128, 128),
        "navy": (0, 0, 128), "turquoise": (64, 224, 208), "aqua": (0, 255, 255),
        "brown": (140, 90, 40), "white": (245, 245, 245), "black": (20, 20, 20),
        "gray": (128, 128, 128), "grey": (128, 128, 128),
    }
    ocean = (0, 105, 148)
    def dist(o):
        words = o.description.lower().split()
        cols = [palette[w] for w in words if w in palette]
        if not cols:
            return float("inf")
        c = cols[0]
        return math.sqrt(sum((a - b) ** 2 for a, b in zip(c, ocean)))
    blocks = [o for o in objs if o.category == "block"]
    if not blocks:
        return
    best = min(blocks, key=dist)
    robot.grasp(best)
    robot.place_on(bowl)
