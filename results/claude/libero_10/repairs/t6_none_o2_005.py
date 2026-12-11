def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()

    def move(pred, place):
        # Retry only on actual primitive failures; never repeat a successful
        # pick/place (observations may be stale, and an empty-gripper "place"
        # can knock already-placed objects over).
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

    # 1) white mug on the plate
    move(is_mug, lambda: robot.place_on(find(is_plate)))

    # 2) pudding to the right (-y) of the plate, clear of plate and mug on it
    plate, mug, pud = find(is_plate), find(is_mug), find(is_pud)
    edge = max(plate.size[1] / 2, mug.size[1] / 2 + 0.01)
    offset = edge + max(pud.size[0], pud.size[1]) / 2 + 0.03
    tx, ty = plate.pos[0], plate.pos[1] - offset
    move(is_pud, lambda: robot.place_at(tx, ty))
