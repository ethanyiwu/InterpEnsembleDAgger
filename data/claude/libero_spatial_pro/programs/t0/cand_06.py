def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    ramekin = next(o for o in objs if o.category == "ramekin")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description] or \
            [o for o in objs if o.category == "bowl"]

    def d(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    # A point between two anchors minimizes the excess of (d1 + d2) over the anchor gap.
    gap = d(plate, ramekin)
    bowl = min(bowls, key=lambda b: d(b, plate) + d(b, ramekin) - gap)

    for _ in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            continue
    robot.place_on(plate)
