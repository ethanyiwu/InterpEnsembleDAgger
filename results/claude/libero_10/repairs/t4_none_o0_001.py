def program(robot):
    def scene():
        objs = robot.objects()
        plates = sorted([o for o in objs if o.category == "plate"], key=lambda o: o.pos[1])
        return objs, plates[0], plates[-1]

    def find(objs, desc):
        return next(o for o in objs if o.description == desc)

    def on_plate(obj, plate):
        return (abs(obj.pos[0] - plate.pos[0]) < plate.size[0] / 2
                and abs(obj.pos[1] - plate.pos[1]) < plate.size[1] / 2
                and obj.pos[2] > plate.pos[2])

    def move(desc, side):
        for _ in range(4):
            objs, right_plate, left_plate = scene()
            target = left_plate if side == "left" else right_plate
            obj = find(objs, desc)
            if on_plate(obj, target):
                return
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(target)

    move("white mug", "left")
    move("yellow and white mug", "right")
    move("white mug", "left")
