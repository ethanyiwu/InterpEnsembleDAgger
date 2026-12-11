def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()

    def mug_ok():
        p, m = find(is_plate), find(is_mug)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2
                and abs(m.pos[1] - p.pos[1]) < p.size[1] / 2)

    def pud_ok():
        p, d = find(is_plate), find(is_pud)
        return (d.pos[1] < p.pos[1] - p.size[1] / 2
                and p.pos[1] - d.pos[1] < p.size[1] / 2 + 0.15
                and abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.05)

    p, d, m = find(is_plate), find(is_pud), find(is_mug)
    r = max(d.size[0], d.size[1]) / 2
    half = max(p.size[1], m.size[1]) / 2
    targets = [(p.pos[0] + dx, p.pos[1] - half - r - gap)
               for gap in (0.05, 0.07, 0.03) for dx in (0.0, -0.03, 0.03)]

    def attempt(pred, place, n=6):
        for i in range(n):
            try:
                robot.grasp(find(pred))
                place(i)
                return True
            except PrimitiveError:
                continue
        return False

    pud_place = lambda i: robot.place_at(*targets[i % len(targets)])
    mug_place = lambda i: robot.place_on(find(is_plate))

    attempt(is_pud, pud_place)
    attempt(is_mug, mug_place)
    for _ in range(2):
        if mug_ok() and pud_ok():
            break
        if not pud_ok():
            attempt(is_pud, pud_place)
        attempt(is_mug, mug_place)
