def program(robot):
    objects = robot.objects()
    block = next(o for o in objects if o.category == "block" and o.description == "red block")
    bowl = min(
        (o for o in objects if o.category == "bowl"),
        key=lambda o: (o.pos[0] - block.pos[0])**2 + (o.pos[1] - block.pos[1])**2
    )
    robot.grasp(block)
    robot.place_on(bowl)
