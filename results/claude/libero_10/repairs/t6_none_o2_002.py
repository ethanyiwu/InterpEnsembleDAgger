def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()

    def pick(o):
        for _ in range(3):
            try:
                robot.grasp(o)
                return
            except PrimitiveError:
                pass
        robot.grasp(o)

    def on_plate(o, p):
        return abs(o.pos[0] - p.pos[0]) < p.size[0] / 2 and abs(o.pos[1] - p.pos[1]) < p.size[1] / 2

    # 1) white mug on the plate (retry if it didn't land)
    for _ in range(3):
        plate, mug = find(is_plate), find(is_mug)
        if on_plate(mug, plate) and mug.pos[2] > plate.pos[2]:
            break
        pick(mug)
        robot.place_on(find(is_plate))

    # 2) pudding to the right (-y) of the plate, close but clear of plate and mug
    for _ in range(3):
        plate, mug, pud = find(is_plate), find(is_mug), find(is_pud)
        edge = max(plate.size[1] / 2, abs(mug.pos[1] - plate.pos[1]) + mug.size[1] / 2)
        offset = edge + pud.size[1] / 2 + 0.03
        tx, ty = plate.pos[0], plate.pos[1] - offset
        if abs(pud.pos[0] - tx) < 0.05 and abs(pud.pos[1] - ty) < 0.05:
            break
        pick(pud)
        robot.place_at(tx, ty)
