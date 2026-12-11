def program(robot):
    objects = robot.objects()
    block = next(o for o in objects if o.category == "block" and o.description == "red block")
    x, y, _ = robot.gripper_pos()
    bowl = min(
        (o for o in objects if o.category == "bowl"),
        key=lambda o: (o.pos[0] - x)**2 + (o.pos[1] - y)**2,
    )
    robot.grasp(block)
    robot.place_on(bowl)
