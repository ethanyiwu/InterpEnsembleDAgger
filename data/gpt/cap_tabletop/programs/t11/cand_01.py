def program(robot):
    objects = robot.objects()
    block = next(o for o in objects
                 if o.category == "block" and o.description == "red block")
    bowl = min((o for o in objects if o.category == "bowl"),
               key=lambda o: sum((a - b) ** 2
                                 for a, b in zip(o.pos, block.pos)))
    robot.grasp(block)
    robot.place_on(bowl)
