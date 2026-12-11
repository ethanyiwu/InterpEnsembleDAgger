def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()

    def mug_ok():
        p, m = find(is_plate), find(is_mug)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.02 and
                abs(m.pos[1] - p.pos[1]) < p.size[1] / 2 + 0.02 and
                m.pos[2] > p.pos[2] + p.size[2] / 2 and
                m.pos[2] - m.size[2] / 2 > p.pos[2] - p.size[2] / 2 - 0.005)

    def pud_ok():
        p, d = find(is_plate), find(is_pud)
        gap = p.pos[1] - d.pos[1]
        return (p.size[1] / 2 < gap < p.size[1] / 2 + 0.10 and
                abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.03 and
                abs(d.pos[2] - p.pos[2]) < 0.05)

    def holding(pred):
        o, g = find(pred), robot.gripper_pos()
        return math.dist(o.pos, g) < max(o.size) + 0.05

    def mug_targets():
        offs = [(0.0, 0.0), (0.01, 0.0), (-0.01, 0.0), (0.0, 0.01), (0.0, -0.01)]
        while True:
            for dx, dy in offs:
                yield lambda: robot.place_on(find(is_plate))
                def go(dx=dx, dy=dy):
                    p = find(is_plate)
                    robot.place_at(p.pos[0] + dx, p.pos[1] + dy)
                yield go

    def pud_targets():
        for extra in (0.035, 0.05, 0.025):
            for dx in (0.0, -0.02, 0.02):
                def go(extra=extra, dx=dx):
                    p, d = find(is_plate), find(is_pud)
                    half = max(d.size[0], d.size[1]) / 2
                    robot.place_at(p.pos[0] + dx,
                                   p.pos[1] - (p.size[1] / 2 + half + extra))
                yield go

    def attempt(pred, ok, targets, tries=6):
        gen = targets()
        held = False
        for _ in range(tries):
            if ok():
                return True
            if not held:
                try:
                    robot.grasp(find(pred))
                    held = True
                except PrimitiveError:
                    continue
            place = next(gen, None)
            if place is None:
                gen = targets()
                place = next(gen)
            try:
                place()
                held = False
            except PrimitiveError:
                held = holding(pred)
        return ok()

    for _ in range(3):
        attempt(is_pud, pud_ok, pud_targets)
        attempt(is_mug, mug_ok, mug_targets)
        if mug_ok() and pud_ok():
            break
