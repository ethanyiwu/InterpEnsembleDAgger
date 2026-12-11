def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    left = [b for b in bowls if b.pos[1] > 0]
    bowl = max(left or bowls, key=lambda b: b.pos[1])
    tray = next(o for o in objs if o.category == "tray" or "tray" in o.description.lower())
    robot.grasp(bowl)
    robot.place_on(tray)
