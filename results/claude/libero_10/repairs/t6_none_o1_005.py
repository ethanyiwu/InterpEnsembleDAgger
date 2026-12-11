def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()

    def pick(pred):
        for _ in range(3):
            try:
                robot.grasp(find(pred))
                return True
            except PrimitiveError:
                pass
        try:
            robot.grasp(find(pred))
            return True
        except PrimitiveError:
            return False

    def on_plate(m):
        p = find(is_plate)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2
                and abs(m.pos[1] - p.pos[1]) < p.size[1] / 2
                and m.pos[2] > p.pos[2])

    # Mug first; alternate between place_on and an explicit place_at over the plate center.
    for i in range(4):
        if on_plate(find(is_mug)):
            break
        if not pick(is_mug):
            continue
        plate = find(is_plate)
        if i % 2 == 0:
            robot.place_on(plate)
        else:
            robot.place_at(plate.pos[0], plate.pos[1])

    def pud_ok():
        plate, pud = find(is_plate), find(is_pud)
        return (pud.pos[1] < plate.pos[1] - plate.size[1] / 2
                and abs(pud.pos[0] - plate.pos[0]) < 0.12
                and not on_plate(pud))

    for _ in range(3):
        if pud_ok():
            break
        plate, mug, pudding = find(is_plate), find(is_mug), find(is_pud)
        right_edge = min(plate.pos[1] - plate.size[1] / 2,
                         mug.pos[1] - mug.size[1] / 2)
        half_pud = max(pudding.size[0], pudding.size[1]) / 2
        ty = right_edge - half_pud - 0.03
        if not pick(is_pud):
            continue
        robot.place_at(plate.pos[0], ty)
