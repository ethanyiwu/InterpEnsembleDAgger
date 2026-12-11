def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    anchors = [o for o in objs if o.category in ("plate", "ramekin")]
    others = [o for o in objs if o.category != "bowl"]

    def d2(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    def between(b):
        for i in range(len(anchors)):
            for j in range(i + 1, len(anchors)):
                if anchors[i].category == anchors[j].category:
                    continue
                a, c = anchors[i].pos, anchors[j].pos
                mx, my = (a[0] + c[0]) / 2, (a[1] + c[1]) / 2
                if math.hypot(b.pos[0] - mx, b.pos[1] - my) < 0.05:
                    return True
        return False

    def next_to(b):
        return any(d2(b, o) < 0.15 for o in others)

    cx = sum(o.pos[0] for o in objs) / len(objs)
    cy = robot.gripper_pos()[1]
    cands = [b for b in bowls if not between(b) and not next_to(b)] or \
            [b for b in bowls if not between(b)] or bowls
    bowl = min(cands, key=lambda o: math.hypot(o.pos[0] - cx, o.pos[1] - cy))
    plate = next(o for o in objs if o.category == "plate")
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
