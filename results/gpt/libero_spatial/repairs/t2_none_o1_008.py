def program(robot):
    objects = robot.objects()
    x, y, _ = robot.gripper_pos()
    bowl = min(
        (o for o in objects if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: (o.pos[0] - x) ** 2 + (o.pos[1] - y) ** 2,
    )
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
