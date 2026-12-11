def program(robot):
    objects = robot.objects()
    bowls = [
        o for o in objects
        if o.category == "bowl" and "black" in o.description.lower()
    ]
    plate = next(o for o in objects if o.category == "plate")

    axis = max(
        (1, 0),
        key=lambda i: max(o.pos[i] for o in bowls) - min(o.pos[i] for o in bowls),
    )
    bowls.sort(key=lambda o: o.pos[axis])
    robot.grasp(bowls[len(bowls) // 2])
    robot.place_on(plate)
