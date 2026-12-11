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

    def target_of(side):
        objs, right_plate, left_plate = scene()
        return objs, (left_plate if side == "left" else right_plate)

    def move(desc, side):
        for attempt in range(6):
            objs, target = target_of(side)
            obj = find(objs, desc)
            if on_plate(obj, target):
                return True
            start = obj.pos
            try:
                robot.grasp(obj)
                held = find(robot.objects(), desc)
                if held.pos[2] < start[2] + 0.01 and math.dist(held.pos, robot.gripper_pos()) > 0.1:
                    continue
                if attempt % 2 == 0:
                    robot.place_on(target)
                else:
                    robot.place_at(target.pos[0], target.pos[1])
            except PrimitiveError:
                continue
            objs, target = target_of(side)
            obj = find(objs, desc)
            if not on_plate(obj, target) and math.dist(obj.pos, start) < 0.01:
                try:
                    robot.grasp(obj)
                    robot.place_at(target.pos[0], target.pos[1])
                except PrimitiveError:
                    pass
        objs, target = target_of(side)
        return on_plate(find(objs, desc), target)

    for _ in range(2):
        move("white mug", "left")
        move("yellow and white mug", "right")
