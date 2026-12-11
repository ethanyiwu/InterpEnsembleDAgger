def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in objs if o.category == "bowl"]
    bowl = min(bowls, key=lambda o: abs(o.pos[0]))
    plate = next(o for o in objs if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
