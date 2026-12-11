def program(robot):
    items = robot.objects()
    bowls = sorted(
        (o for o in items if "bowl" in o.description.lower() and "black" in o.description.lower()),
        key=lambda o: o.pos[0],
    )
    back_bowl = bowls[-1]
    plate = min(
        (o for o in items if "plate" in o.description.lower() or o.category == "plate"),
        key=lambda o: o.size[2],
    )
    attempts = 0
    while True:
        try:
            robot.grasp(back_bowl)
            break
        except PrimitiveError:
            attempts += 1
            if attempts >= 3:
                raise
    robot.place_on(plate)
