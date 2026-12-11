def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    ahead = [b for b in bowls if b.pos[0] > plate.pos[0]] or bowls
    bowl = min(ahead, key=lambda b: math.hypot(b.pos[0] - plate.pos[0], b.pos[1] - plate.pos[1]))
    robot.grasp(bowl)
    robot.place_on(plate)
