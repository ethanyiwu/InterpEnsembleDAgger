def program(robot):
    objs = robot.objects()
    xs = [o.pos[0] for o in objs]
    ys = [o.pos[1] for o in objs]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    wx, wy = max(x1 - x0, 1e-6), max(y1 - y0, 1e-6)

    def in_center(o):
        return (x0 + wx / 3 <= o.pos[0] <= x1 - wx / 3 and
                y0 + wy / 3 <= o.pos[1] <= y1 - wy / 3)

    def ndist(o):
        return math.hypot((o.pos[0] - cx) / wx, (o.pos[1] - cy) / wy)

    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    if not bowls:
        bowls = [o for o in objs if o.category == "bowl"]
    bowl = min(bowls, key=lambda o: (not in_center(o), ndist(o)))
    plate = min([o for o in objs if o.category == "plate"],
                key=lambda p: math.hypot(p.pos[0] - bowl.pos[0], p.pos[1] - bowl.pos[1]))

    for _ in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            pass
    robot.place_on(plate)
