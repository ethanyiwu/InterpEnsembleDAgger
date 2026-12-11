def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pudding = lambda o: "pudding" in o.description.lower()

    def held():
        g = robot.gripper_pos()
        o = min(robot.objects(), key=lambda o: math.dist(o.pos, g))
        return o if math.dist(o.pos, g) < 0.15 else None

    def pick(pred):
        for _ in range(4):
            before = {o.description: o.pos for o in robot.objects()}
            try:
                robot.grasp(find(pred))
            except PrimitiveError:
                pass
            h = held()
            if h is not None and pred(h):
                return
            if h is not None:
                p = before.get(h.description, h.pos)
                robot.place_at(p[0], p[1])
        robot.grasp(find(pred))

    def on_plate(o, plate):
        return (abs(o.pos[0] - plate.pos[0]) < plate.size[0] / 2
                and abs(o.pos[1] - plate.pos[1]) < plate.size[1] / 2
                and o.pos[2] > plate.pos[2])

    for _ in range(3):
        pick(is_mug)
        robot.place_on(find(is_plate))
        if on_plate(find(is_mug), find(is_plate)):
            break

    for _ in range(3):
        plate = find(is_plate)
        mug = find(is_mug)
        pudding = find(is_pudding)
        half = max(plate.size[1], mug.size[1]) / 2
        offset = half + max(pudding.size[0], pudding.size[1]) / 2 + 0.03
        tx, ty = plate.pos[0], plate.pos[1] - offset
        pick(is_pudding)
        robot.place_at(tx, ty)
        p = find(is_pudding)
        if abs(p.pos[0] - tx) < 0.05 and abs(p.pos[1] - ty) < 0.05:
            break
