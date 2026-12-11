def program(robot):
    objects = robot.objects()
    block = [o for o in objects if o.category == "block" and o.description == "red block"][0]
    bowl = [o for o in objects if o.category == "bowl" and o.description == "green bowl"][0]
    robot.grasp(block)
    robot.place_on(bowl)
