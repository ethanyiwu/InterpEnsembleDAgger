def program(robot):
    objects = robot.objects()
    block = [o for o in objects if o.category == "block" and "red" in o.description][0]
    bowl = [o for o in objects if o.category == "bowl" and "green" in o.description][0]
    robot.grasp(block)
    robot.place_on(bowl)
