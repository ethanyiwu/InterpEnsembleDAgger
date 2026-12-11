def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    px, py = plate.pos[0], plate.pos[1]
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description and o.pos[0] > px]
    if not bowls:
        bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0] - px, o.pos[1] - py))
    robot.grasp(bowl)
    robot.place_on(plate)
