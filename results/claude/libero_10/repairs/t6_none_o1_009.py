def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()

    def do(pred, place):
        for _ in range(3):
            try:
                robot.grasp(find(pred))
            except PrimitiveError:
                continue
            try:
                place()
                return True
            except PrimitiveError:
                continue
        return False

    do(is_mug, lambda: robot.place_on(find(is_plate)))

    def place_pud():
        plate, pud = find(is_plate), find(is_pud)
        half_pud = max(pud.size[0], pud.size[1]) / 2
        ty = plate.pos[1] - plate.size[1] / 2 - half_pud - 0.03
        robot.place_at(plate.pos[0], ty)

    do(is_pud, place_pud)
