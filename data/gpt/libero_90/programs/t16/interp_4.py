def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    source = min(bowls, key=lambda o: o.pos[0])
    cx = sum(o.pos[0] for o in objects) / len(objects)
    cy = sum(o.pos[1] for o in objects) / len(objects)
    target = min(
        (o for o in bowls if o is not source),
        key=lambda o: (o.pos[0] - cx)**2 + (o.pos[1] - cy)**2
    )
    robot.grasp(source)
    robot.place_on(target)
