def program(robot):
    objects = robot.objects()
    red = next(o for o in objects
               if o.category == "block" and o.description == "red block")
    bowl = min(
        (o for o in objects if o.category == "bowl"),
        key=lambda o: sum((o.pos[i] - red.pos[i]) ** 2 for i in range(3))
    )
    robot.grasp(red)
    robot.place_on(bowl)
