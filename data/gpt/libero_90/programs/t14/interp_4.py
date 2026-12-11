def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if o.category == "bowl"]
    cx = sum(o.pos[0] for o in bowls) / len(bowls)
    cy = sum(o.pos[1] for o in bowls) / len(bowls)
    bowl = min(
        (o for o in bowls if "black" in o.description.lower().split()),
        key=lambda o: (o.pos[0] - cx)**2 + (o.pos[1] - cy)**2
    )
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
