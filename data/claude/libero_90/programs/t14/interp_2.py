def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    plate = next(o for o in objs if o.category == "plate")
    cx = sum(b.pos[0] for b in bowls) / len(bowls)
    cy = sum(b.pos[1] for b in bowls) / len(bowls)
    target = min(bowls, key=lambda b: math.hypot(b.pos[0] - cx, b.pos[1] - cy))
    robot.grasp(target)
    robot.place_on(plate)
