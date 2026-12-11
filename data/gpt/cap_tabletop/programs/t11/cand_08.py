def program(robot):
    objects = robot.objects()
    block = next(o for o in objects
                 if o.category == "block" and "red" in o.description.lower().split())
    bowls = [o for o in objects if o.category == "bowl"]
    bowls.sort(key=lambda o: math.hypot(o.pos[0] - block.pos[0],
                                       o.pos[1] - block.pos[1]))
    robot.grasp(block)
    robot.place_on(bowls[0])
