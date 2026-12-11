def program(robot):
    def plates():
        objs = robot.objects()
        ps = sorted([o for o in objs if o.category == "plate"], key=lambda o: o.pos[1])
        return objs, ps[0], ps[-1]  # right = min y, left = max y

    def state(desc, side):
        objs, right, left = plates()
        obj = next(o for o in objs if o.description == desc)
        return obj, (left if side == "left" else right)

    def on_plate(obj, plate):
        return (abs(obj.pos[0] - plate.pos[0]) < plate.size[0] / 2 + 0.02
                and abs(obj.pos[1] - plate.pos[1]) < plate.size[1] / 2 + 0.02
                and obj.pos[2] > plate.pos[2])

    def try_place(desc, side):
        tries = [None, (0, 0), (0, -0.03), (0, -0.05), (-0.03, -0.04)]
        for t in tries:
            obj, target = state(desc, side)
            if on_plate(obj, target):
                return True
            s = 1 if target.pos[1] >= 0 else -1
            try:
                robot.grasp(obj)
                if t is None:
                    robot.place_on(target)
                else:
                    robot.place_at(target.pos[0] + t[0], target.pos[1] + s * t[1])
            except PrimitiveError:
                continue
        obj, target = state(desc, side)
        return on_plate(obj, target)

    def move(desc, side):
        if try_place(desc, side):
            return True
        # Plate may be out of reach: pull it closer to the center, then retry.
        for shift in (0.08, 0.14):
            obj, target = state(desc, side)
            s = 1 if target.pos[1] >= 0 else -1
            try:
                robot.grasp(target)
                robot.place_at(target.pos[0], target.pos[1] - s * shift)
            except PrimitiveError:
                pass
            if try_place(desc, side):
                return True
        return False

    for _ in range(2):
        move("white mug", "left")
        move("yellow and white mug", "right")
