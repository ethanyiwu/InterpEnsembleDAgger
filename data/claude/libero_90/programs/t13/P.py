def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in objs if o.category == "bowl"]
    plate = next(o for o in objs if o.category == "plate")
    bowl = max(bowls, key=lambda o: o.pos[0])
    robot.grasp(bowl)
    robot.place_on(plate)
