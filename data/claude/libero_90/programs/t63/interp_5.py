def program(robot):
    objs = robot.objects()
    keys = ("bowl", "basin", "dish")
    def is_bowl(o):
        c, d = o.category.lower(), o.description.lower()
        if c in ("tray", "plate", "basket"):
            return False
        return c in keys or any(k in d for k in keys)
    bowls = sorted([o for o in objs if is_bowl(o)], key=lambda o: o.pos[1])
    tray = next(o for o in objs if o.category == "tray" or "tray" in o.description.lower())
    right, left = bowls[0], bowls[-1]
    robot.grasp(left)
    robot.place_on(right)
    robot.grasp(right)
    robot.place_on(tray)
