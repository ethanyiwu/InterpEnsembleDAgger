def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    # Table center: middle of the region spanned by the objects on the table
    xs = [o.pos[0] for o in objs]
    ys = [o.pos[1] for o in objs]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0] - cx, o.pos[1] - cy))
    plate = next(o for o in objs if o.category == "plate")
    for _ in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            pass
    robot.place_on(plate)
