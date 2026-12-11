def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pudding = lambda o: "pudding" in o.description.lower()

    def pick(pred):
        for _ in range(3):
            try:
                robot.grasp(find(pred))
                return True
            except PrimitiveError:
                pass
        return False

    def mug_on_plate():
        p, m = find(is_plate), find(is_mug)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.02 and
                abs(m.pos[1] - p.pos[1]) < p.size[1] / 2 + 0.02 and
                m.pos[2] > p.pos[2] + 0.005)

    def pud_right():
        p, d = find(is_plate), find(is_pudding)
        return (d.pos[1] < p.pos[1] - p.size[1] / 2 and
                abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.05)

    def place_mug():
        for _ in range(3):
            if mug_on_plate():
                return
            if pick(is_mug):
                try:
                    robot.place_on(find(is_plate))
                except PrimitiveError:
                    pass

    def place_pud():
        for margin in (0.04, 0.07, 0.10):
            if pud_right():
                return
            plate, pud = find(is_plate), find(is_pudding)
            px, py = plate.pos[0], plate.pos[1]
            edge = py - plate.size[1] / 2
            mug = find(is_mug)
            if mug_on_plate():
                edge = min(edge, mug.pos[1] - max(mug.size[0], mug.size[1]) / 2)
            y = edge - max(pud.size[0], pud.size[1]) / 2 - margin
            if pick(is_pudding):
                try:
                    robot.place_at(px, y)
                except PrimitiveError:
                    pass

    for _ in range(2):
        place_mug()
        place_pud()
        if mug_on_plate() and pud_right():
            break
