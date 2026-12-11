def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    ramekin = next(o for o in objs if o.category == "ramekin")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    if not bowls:
        bowls = [o for o in objs if o.category == "bowl"]

    ax, ay = plate.pos[0], plate.pos[1]
    bx, by = ramekin.pos[0], ramekin.pos[1]
    dx, dy = bx - ax, by - ay
    L2 = dx * dx + dy * dy

    def seg_dist(o):
        px, py = o.pos[0], o.pos[1]
        t = 0.0 if L2 == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / L2))
        cx, cy = ax + t * dx, ay + t * dy
        return math.hypot(px - cx, py - cy)

    bowl = min(bowls, key=seg_dist)
    robot.grasp(bowl)
    robot.place_on(plate)
