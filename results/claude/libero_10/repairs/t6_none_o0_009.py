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
                continue
        return False

    plate, mug, pud = find(is_plate), find(is_mug), find(is_pudding)
    px, py = plate.pos[0], plate.pos[1]
    edge = min(py - plate.size[1] / 2, py - max(mug.size[0], mug.size[1]) / 2)
    y = edge - min(pud.size[0], pud.size[1]) / 2 - 0.03

    if pick(is_mug):
        robot.place_on(plate)
    if pick(is_pudding):
        robot.place_at(px, y)
