def program(robot):
    objs = robot.objects()
    ramekins = [o for o in objs if o.category == "ramekin"]
    plates = [o for o in objs if o.category == "plate"]
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    if not ramekins or not plates or not bowls:
        return

    def gap(a, b):
        gx = max(0.0, abs(a.pos[0] - b.pos[0]) - (a.size[0] + b.size[0]) / 2)
        gy = max(0.0, abs(a.pos[1] - b.pos[1]) - (a.size[1] + b.size[1]) / 2)
        return math.hypot(gx, gy)

    def blocked(a, b):
        ax, ay = a.pos[0], a.pos[1]
        dx, dy = b.pos[0] - ax, b.pos[1] - ay
        L2 = dx * dx + dy * dy
        if L2 == 0:
            return False
        for o in objs:
            if o is a or o is b:
                continue
            t = ((o.pos[0] - ax) * dx + (o.pos[1] - ay) * dy) / L2
            if 0 < t < 1:
                px, py = ax + t * dx, ay + t * dy
                if math.hypot(o.pos[0] - px, o.pos[1] - py) < min(o.size[0], o.size[1]) / 2:
                    return True
        return False

    best, best_gap = None, 0.05
    for b in bowls:
        for r in ramekins:
            g = gap(b, r)
            if g < best_gap and not blocked(b, r):
                best, best_gap = b, g
    if best is None:
        return

    plate = min(plates, key=lambda p: math.hypot(p.pos[0] - best.pos[0], p.pos[1] - best.pos[1]))
    robot.grasp(best)
    robot.place_on(plate)
