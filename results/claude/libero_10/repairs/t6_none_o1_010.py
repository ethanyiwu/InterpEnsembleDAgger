def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()

    def mug_ok():
        p, m = find(is_plate), find(is_mug)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2
                and abs(m.pos[1] - p.pos[1]) < p.size[1] / 2
                and m.pos[2] > p.pos[2])

    def target():
        p, d = find(is_plate), find(is_pud)
        ty = p.pos[1] - p.size[1] / 2 - d.size[1] / 2 - 0.02
        return p.pos[0], ty

    def pud_ok():
        d = find(is_pud)
        tx, ty = target()
        return abs(d.pos[0] - tx) < 0.04 and abs(d.pos[1] - ty) < 0.04

    def do(pred, place, ok):
        for _ in range(4):
            if ok():
                return True
            try:
                robot.grasp(find(pred))
                place()
            except PrimitiveError:
                continue
        return ok()

    do(is_mug, lambda: robot.place_on(find(is_plate)), mug_ok)
    do(is_pud, lambda: robot.place_at(*target()), pud_ok)
    do(is_mug, lambda: robot.place_on(find(is_plate)), mug_ok)
