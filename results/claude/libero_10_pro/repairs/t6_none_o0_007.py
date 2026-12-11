def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pudding = lambda o: "pudding" in o.description.lower()

    def held_other(pred):
        g = robot.gripper_pos()
        for o in robot.objects():
            if not pred(o) and math.dist(o.pos, g) < 0.08:
                return o
        return None

    def pick(pred):
        for _ in range(6):
            before = {o.description: o.pos for o in robot.objects()}
            target = find(pred)
            try:
                robot.grasp(target)
            except PrimitiveError:
                continue
            now = find(pred).pos
            if now[2] > target.pos[2] + 0.02 or math.dist(now, robot.gripper_pos()) < 0.08:
                return True
            h = held_other(pred)
            if h is not None:
                p = before.get(h.description, h.pos)
                try:
                    robot.place_at(p[0], p[1])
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
    for _ in range(4):
        p = find(is_pudding)
        if abs(p.pos[0] - tx) < 0.05 and abs(p.pos[1] - ty) < 0.05:
            break
        if pick(is_pudding):
            try:
                robot.place_at(tx, ty)
            except PrimitiveError:
                pass
