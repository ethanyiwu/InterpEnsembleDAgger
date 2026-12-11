def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()

    def pick(pred):
        for _ in range(5):
            o = find(pred)
            z0 = o.pos[2]
            try:
                robot.grasp(o)
            except PrimitiveError:
                continue
            o2 = find(pred)
            g = robot.gripper_pos()
            held = o2.pos[2] > z0 + 0.02 or math.dist(o2.pos, g) < 0.08
            if held:
                return True
        return False

    def on_plate(o, p):
        return (abs(o.pos[0] - p.pos[0]) < p.size[0] / 2
                and abs(o.pos[1] - p.pos[1]) < p.size[1] / 2
                and o.pos[2] > p.pos[2])

    # 1) white mug on the plate
    for _ in range(4):
        if on_plate(find(is_mug), find(is_plate)):
            break
        if pick(is_mug):
            robot.place_on(find(is_plate))

    # 2) pudding to the right (-y) of the plate, clear of plate and mug
    for _ in range(4):
        plate, mug, pud = find(is_plate), find(is_mug), find(is_pud)
        edge = plate.size[1] / 2
        if on_plate(mug, plate):
            edge = max(edge, plate.pos[1] - mug.pos[1] + mug.size[1] / 2)
        offset = edge + pud.size[1] / 2 + 0.03
        tx, ty = plate.pos[0], plate.pos[1] - offset
        if abs(pud.pos[0] - tx) < 0.05 and abs(pud.pos[1] - ty) < 0.05:
            break
        if pick(is_pud):
            robot.place_at(tx, ty)
