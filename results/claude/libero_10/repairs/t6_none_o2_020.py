def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()

    def mug_on_plate():
        p, m = find(is_plate), find(is_mug)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.03 and
                abs(m.pos[1] - p.pos[1]) < p.size[1] / 2 + 0.03 and
                m.pos[2] > p.pos[2] + p.size[2] / 2)

    def pud_right():
        p, d = find(is_plate), find(is_pud)
        off = p.pos[1] - d.pos[1]
        return (abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.05 and
                p.size[1] / 2 < off < p.size[1] / 2 + 0.2)

    def place_mug(i):
        robot.place_on(find(is_plate))

    def place_pud(i):
        p, d = find(is_plate), find(is_pud)
        half = max(d.size[:2]) / 2
        extra = (0.03, 0.05, 0.02, 0.07)[i % 4]
        dx = (0.0, 0.02, -0.02, 0.0)[i % 4]
        robot.place_at(p.pos[0] + dx, p.pos[1] - (p.size[1] / 2 + half + extra))

    def move(pred, place, ok, tries=3):
        for i in range(tries):
            if ok():
                return True
            try:
                robot.grasp(find(pred))
                place(i)
            except PrimitiveError:
                continue
        return ok()

    # Place the pudding first so the mug on the plate cannot block or
    # knock it, then put the mug on the plate.
    for _ in range(2):
        move(is_pud, place_pud, pud_right)
        move(is_mug, place_mug, mug_on_plate)
        if mug_on_plate() and pud_right():
            break
