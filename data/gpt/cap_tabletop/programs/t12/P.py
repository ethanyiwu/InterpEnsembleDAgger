def program(robot):
    objects = robot.objects()
    block = next(o for o in objects if o.description == "red block")
    bowl = next(o for o in objects if o.description == "green bowl")
    robot.grasp(block)
    robot.place_on(bowl)
