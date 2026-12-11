def program(robot):
    objects = robot.objects()
    block = next(o for o in objects if o.category == "block" and "red" in o.description.lower().split())
    bowl = next(o for o in objects if o.category == "bowl" and "green" in o.description.lower().split())
    robot.grasp(block)
    robot.place_on(bowl)
