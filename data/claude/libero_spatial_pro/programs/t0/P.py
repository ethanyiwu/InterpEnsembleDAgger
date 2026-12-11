def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    ramekin = next(o for o in objs if o.category == "ramekin")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]

    px, py = plate.pos[0], plate.pos[1]
    rx, ry = ramekin.pos[0], ramekin.pos[1]
    vx, vy = rx - px, ry - py
    L2 = vx * vx + vy * vy or 1e-9

    def seg_dist(o):
        t = ((o.pos[0] - px) * vx + (o.pos[1] - py) * vy) / L2
        t = max(0.0, min(1.0, t))
        cx, cy = px + t * vx, py + t * vy
        return math.hypot(o.pos[0] - cx, o.pos[1] - cy)

    bowl = min(bowls, key=seg_dist)

    for _ in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            continue
    robot.place_on(plate)
