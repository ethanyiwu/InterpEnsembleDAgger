def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    def pick(o):
        for _ in range(3):
            try:
                robot.grasp(o)
                return
            except PrimitiveError:
                pass
        robot.grasp(o)

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pudding = lambda o: "pudding" in o.description.lower()

    def on_plate(o, p):
        return (abs(o.pos[0] - p.pos[0]) < p.size[0] / 2
                and abs(o.pos[1] - p.pos[1]) < p.size[1] / 2
                and o.pos[2] > p.pos[2])

    for _ in range(3):
        pick(find(is_mug))
        robot.place_on(find(is_plate))
        if on_plate(find(is_mug), find(is_plate)):
            break

    for _ in range(3):
        plate = find(is_plate)
        mug = find(is_mug)
        pudding = find(is_pudding)
        half = max(plate.size[1], mug.size[1]) / 2
        offset = half + max(pudding.size[0], pudding.size[1]) / 2 + 0.02
        tx, ty = plate.pos[0], plate.pos[1] - offset
        pick(pudding)
        robot.place_at(tx, ty)
        p = find(is_pudding)
        plate = find(is_plate)
        if (p.pos[1] < plate.pos[1] - plate.size[1] / 2
                and abs(p.pos[0] - plate.pos[0]) < plate.size[0] / 2 + 0.03
                and math.hypot(p.pos[0] - tx, p.pos[1] - ty) < 0.05):
            break
