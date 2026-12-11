def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in objs if o.category == "bowl"]
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0], o.pos[1]))
    plates = [o for o in objs if o.category == "plate"]
    plate = min(plates, key=lambda p: math.hypot(p.pos[0] - bowl.pos[0], p.pos[1] - bowl.pos[1]))
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
