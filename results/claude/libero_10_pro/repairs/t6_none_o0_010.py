def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pudding = lambda o: "pudding" in o.description.lower()

    def held_other(pred):
        g = robot.gripper_pos()
        best, bd = None, 0.1
        for o in robot.objects():
            d = math.dist(o.pos, g)
            if not pred(o) and d < bd:
                best, bd = o, d
        return best

    def free_spot(avoid):
        objs = [o for o in robot.objects() if o is not avoid]
        for x in (-0.15, -0.05, 0.05, 0.15):
            for y in (0.25, -0.25, 0.2, -0.2):
                if all(math.dist((x, y), o.pos[:2]) > 0.15 for o in objs):
                    return x, y
        return -0.15, 0.25

    def is_held(pred, start):
        o = find(pred)
        g = robot.gripper_pos()
        return (o.pos[2] > start[2] + 0.02 or math.dist(o.pos, start) > 0.02
                or math.dist(o.pos, g) < 0.08)

    def pick(pred):
        for _ in range(6):
            target = find(pred)
            start = target.pos
            try:
                robot.grasp(target)
            except PrimitiveError:
                continue
            if is_held(pred, start):
                return True
            h = held_other(pred)
            if h is None:
                return True
            x, y = free_spot(h)
            try:
                robot.place_at(x, y)
            except PrimitiveError:
                pass
        return False

    def on_plate(o, plate):
        return (abs(o.pos[0] - plate.pos[0]) < plate.size[0] / 2
                and abs(o.pos[1] - plate.pos[1]) < plate.size[1] / 2
                and o.pos[2] > plate.pos[2])

    for _ in range(4):
        if on_plate(find(is_mug), find(is_plate)):
            break
        if pick(is_mug):
            try:
                robot.place_on(find(is_plate))
            except PrimitiveError:
                pass

    plate = find(is_plate)
    mug = find(is_mug)
    pudding = find(is_pudding)
    half = max(plate.size[1], mug.size[1]) / 2
    offset = half + max(pudding.size[0], pudding.size[1]) / 2 + 0.03
    tx, ty = plate.pos[0], plate.pos[1] - offset
    cands = [(tx, ty), (tx, ty - 0.03), (tx - 0.04, ty), (tx + 0.04, ty)]
    for i in range(6):
        p = find(is_pudding)
        if abs(p.pos[0] - tx) < 0.05 and abs(p.pos[1] - ty) < 0.05 and p.pos[1] < plate.pos[1]:
            break
        if pick(is_pudding):
            cx, cy = cands[i % len(cands)]
            try:
                robot.place_at(cx, cy)
            except PrimitiveError:
                pass
