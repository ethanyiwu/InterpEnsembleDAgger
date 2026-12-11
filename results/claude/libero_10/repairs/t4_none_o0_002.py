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

    def moved(a, b):
        return math.dist(a, b) > 0.01

    def move(desc, side):
        for _ in range(8):
            objs, right_plate, left_plate = scene()
            target = left_plate if side == "left" else right_plate
            obj = find(objs, desc)
            if on_plate(obj, target):
                return True
            start = obj.pos
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            lifted = find(robot.objects(), desc)
            if not moved(start, lifted.pos) and lifted.pos[2] <= start[2] + 0.01:
                # grasp silently failed; nudge gripper by placing nothing and retry
                continue
            robot.place_on(target)
        objs, right_plate, left_plate = scene()
        return on_plate(find(objs, desc), left_plate if side == "left" else right_plate)

    move("white mug", "left")
    move("yellow and white mug", "right")
    move("white mug", "left")
    move("yellow and white mug", "right")
