def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    # "table center": estimate it as the center of the object layout's bounding box,
    # since the world origin is not reliably the table center
    xs = [o.pos[0] for o in objs]
    ys = [o.pos[1] for o in objs]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0] - cx, o.pos[1] - cy))
    plate = next(o for o in objs if o.category == "plate")
    for i in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if i == 2:
                raise
    robot.place_on(plate)
