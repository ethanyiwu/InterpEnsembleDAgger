def program(robot):
    objects = robot.objects()
    block = next(o for o in objects
                 if o.category == "block" and o.description == "red block")
    bowl = min((o for o in objects if o.category == "bowl"),
               key=lambda o: sum((o.pos[i] - block.pos[i]) ** 2
                                 for i in range(3)))
    robot.grasp(block)
    robot.place_on(bowl)
