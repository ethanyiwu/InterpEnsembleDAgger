def program(robot):
    objs = robot.objects()
    box = next((o for o in objs if o.category == "cookie_box" or "cookie" in o.description), None)
    plate = next((o for o in objs if o.category == "plate"), None)
    if box is None or plate is None:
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
                if math.hypot(o.pos[0] - px, o.pos[1] - py) < max(o.size[0], o.size[1]) / 2:
                    return True
        return False

    THRESH = 0.05
    cands = [o for o in objs if o.category == "bowl" and "black" in o.description
             and gap(o, box) <= THRESH and not blocked(box, o)]
    if not cands:
        return  # instruction unsatisfiable under adjacency reading
    bowl = min(cands, key=lambda o: gap(o, box))

    for _ in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            pass
    else:
        return
    robot.place_on(plate)
