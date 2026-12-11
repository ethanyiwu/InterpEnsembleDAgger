def program(robot):
    objects = robot.objects()
    bowls = [
        o for o in objects
        if o.category == "bowl" and "black" in o.description.lower()
    ]
    plate = next(o for o in objects if o.category == "plate")

    def axis_score(axis):
        coords = sorted(o.pos[axis] for o in bowls)
        gap = min((b - a for a, b in zip(coords, coords[1:])), default=0)
        return gap * (2 if axis == 0 else 1), coords[-1] - coords[0]

    axis = max((1, 0), key=axis_score)
    bowls.sort(key=lambda o: o.pos[axis])
    robot.grasp(bowls[len(bowls) // 2])
    robot.place_on(plate)
