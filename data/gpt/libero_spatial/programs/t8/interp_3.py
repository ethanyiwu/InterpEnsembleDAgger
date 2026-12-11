def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    bowls = [
        o for o in objects
        if o.category == "bowl" and "black" in o.description.lower().split()
        and (
            abs(o.pos[0] - plate.pos[0]) >= (o.size[0] + plate.size[0]) / 2
            or abs(o.pos[1] - plate.pos[1]) >= (o.size[1] + plate.size[1]) / 2
        )
    ]
    bowl = min(bowls, key=lambda o:
               (o.pos[0] - plate.pos[0]) ** 2 +
               (o.pos[1] - plate.pos[1]) ** 2)
    robot.grasp(bowl)
    robot.place_on(plate)
