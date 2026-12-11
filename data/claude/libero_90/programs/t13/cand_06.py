def program(robot):
    objs = robot.objects()
    plate = [o for o in objs if "plate" in o.description.lower()][0]
    bowls = sorted(
        (o for o in objs if "bowl" in o.description.lower() and "black" in o.description.lower()),
        key=lambda o: -o.pos[0],
    )
    if not bowls:
        bowls = sorted((o for o in objs if o.category == "bowl"), key=lambda o: -o.pos[0])
    robot.grasp(bowls[0])
    robot.place_on(plate)
