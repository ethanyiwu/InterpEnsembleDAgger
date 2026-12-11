def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pudding = lambda o: "pudding" in o.description.lower()

    def pick(pred):
        for _ in range(4):
            try:
                robot.grasp(find(pred))
                return True
            except PrimitiveError:
                continue
        return False

    def mug_ok():
        o, p = find(is_mug), find(is_plate)
        return (abs(o.pos[0] - p.pos[0]) < p.size[0] / 2
                and abs(o.pos[1] - p.pos[1]) < p.size[1] / 2
                and o.pos[2] > p.pos[2])

    def pudding_ok():
        q, p = find(is_pudding), find(is_plate)
        return (q.pos[1] < p.pos[1] - p.size[1] / 2
                and abs(q.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.05
                and q.pos[2] < p.pos[2] + p.size[2] + 0.02)

    def place_pudding():
        plate, mug, pud = find(is_plate), find(is_mug), find(is_pudding)
        # leave room for the mug (which may overhang the plate) on the right side
        edge = min(plate.pos[1] - plate.size[1] / 2,
                   plate.pos[1] - max(mug.size[0], mug.size[1]) / 2)
        y = edge - max(pud.size[0], pud.size[1]) / 2 - 0.05
        if pick(is_pudding):
            robot.place_at(plate.pos[0], y)

    def place_mug():
        if pick(is_mug):
            robot.place_on(find(is_plate))

    # Place the pudding first so carrying it can't knock the mug off the plate.
    for _ in range(3):
        if not pudding_ok():
            place_pudding()
        if not mug_ok():
            place_mug()
        if mug_ok() and pudding_ok():
            break
