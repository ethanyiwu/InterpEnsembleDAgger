def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()

    def held(pred, z0):
        o = find(pred)
        g = robot.gripper_pos()
        return (o.pos[2] > z0 + 0.02
                or math.dist(o.pos, g) < 0.08)

    def pick(pred):
        for _ in range(6):
            z0 = find(pred).pos[2]
            try:
                robot.grasp(find(pred))
            except PrimitiveError:
                continue
            if held(pred, z0):
                return True
        return False

    def on_plate(m):
        p = find(is_plate)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.03
                and abs(m.pos[1] - p.pos[1]) < p.size[1] / 2 + 0.03
                and m.pos[2] > p.pos[2] + 0.01)

    for _ in range(4):
        if on_plate(find(is_mug)):
            break
        if pick(is_mug):
            robot.place_on(find(is_plate))

    def pud_ok():
        plate, pud = find(is_plate), find(is_pud)
        return (pud.pos[1] < plate.pos[1] - plate.size[1] / 2
                and abs(pud.pos[0] - plate.pos[0]) < 0.15
                and not on_plate(pud))

    for _ in range(4):
        if pud_ok():
            break
        plate, pud = find(is_plate), find(is_pud)
        half_pud = max(pud.size[0], pud.size[1]) / 2
        ty = plate.pos[1] - plate.size[1] / 2 - half_pud - 0.04
        if pick(is_pud):
            robot.place_at(plate.pos[0], ty)
