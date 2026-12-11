def program(robot):
    objs = robot.objects()

    def is_bowl_like(o):
        text = (o.category + " " + o.description).lower()
        return any(k in text for k in ("bowl", "dish", "cup"))

    bowls = [o for o in objs if is_bowl_like(o)]
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])
    tray = next(o for o in objs
                if "tray" in (o.category + " " + o.description).lower())

    robot.grasp(right)
    robot.place_on(left)
    robot.grasp(left)
    robot.place_on(tray)
