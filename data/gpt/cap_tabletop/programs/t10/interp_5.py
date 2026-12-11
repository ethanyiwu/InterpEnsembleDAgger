def program(robot):
    objects = robot.objects()
    block = next(o for o in objects
                 if o.category == "block" and "red" in o.description.split())
    x, y, _ = block.pos
    bowl = min((o for o in objects if o.category == "bowl"),
               key=lambda o: (o.pos[0] - x)**2 + (o.pos[1] - y)**2)
    robot.grasp(block)
    robot.place_on(bowl)
