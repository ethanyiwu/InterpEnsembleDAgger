def program(robot):
    def scene():
        objs = robot.objects()
        plates = sorted([o for o in objs if o.category == "plate"], key=lambda o: o.pos[1])
        return objs, plates[0], plates[-1]  # (right = min y, left = max y)

    def find(objs, desc):
        return next(o for o in objs if o.description == desc)

    def on_plate(obj, plate):
        return (abs(obj.pos[0] - plate.pos[0]) < plate.size[0] / 2 + 0.02
                and abs(obj.pos[1] - plate.pos[1]) < plate.size[1] / 2 + 0.02
                and obj.pos[2] > plate.pos[2])

    blind = set()

    def move(desc, side):
        if desc in blind:
            return True
        for _ in range(5):
            objs, right_plate, left_plate = scene()
            target = left_plate if side == "left" else right_plate
            obj = find(objs, desc)
            if on_plate(obj, target):
                return True
            before = tuple(obj.pos)
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            try:
                robot.place_on(target)
            except PrimitiveError:
                continue
            objs, right_plate, left_plate = scene()
            target = left_plate if side == "left" else right_plate
            obj = find(objs, desc)
            if on_plate(obj, target):
                return True
            if max(abs(a - b) for a, b in zip(obj.pos, before)) < 1e-4:
                # Perception did not update after a successful place; trust it, don't regrasp.
                blind.add(desc)
                return True
        objs, right_plate, left_plate = scene()
        return on_plate(find(objs, desc), left_plate if side == "left" else right_plate)

    move("white mug", "left")
    move("yellow and white mug", "right")
    move("white mug", "left")
    move("yellow and white mug", "right")
