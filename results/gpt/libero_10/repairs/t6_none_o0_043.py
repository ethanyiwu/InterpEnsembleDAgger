def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objects
                   if "chocolate pudding" in o.description.lower())

    def find(obj, xy):
        return min((o for o in objects if o.description == obj.description),
                   key=lambda o: math.dist(o.pos[:2], xy))

    def destination(item, anchor, side):
        half_x = (item.size[0] + anchor.size[0]) / 2
        plate_width = max(plate.size[1], mug.size[1])
        half_y = (plate_width + pudding.size[1]) / 2

        for gap in (0.02, 0.03, 0.005, 0.05, 0.06, 0.065, 0.08, 0.14, 0.20):
            y = anchor.pos[1] + side * (half_y + gap)
            for offset in (0, -0.3, 0.3, -0.6, 0.6, -0.9, 0.9):
                x = anchor.pos[0] + offset * half_x
                if all(o is item or (item is pudding and o is mug)
                       or abs(x - o.pos[0]) >= (item.size[0] + o.size[0]) / 2 + 0.002
                       or abs(y - o.pos[1]) >= (item.size[1] + o.size[1]) / 2 + 0.002
                       for o in objects):
                    return x, y
        return None

    edge_gap = (plate.pos[1] - pudding.pos[1]
                - (plate.size[1] + pudding.size[1]) / 2)
    beside = (0 <= edge_gap <= 0.04
              and abs(plate.pos[0] - pudding.pos[0])
              < (plate.size[0] + pudding.size[0]) / 2)

    target = None
    if not beside:
        target = destination(pudding, plate, -1)
        if target is None:
            plate_target = destination(plate, pudding, 1)
            if plate_target is None:
                raise RuntimeError("No clear placement beside the plate")
            robot.grasp(plate)
            robot.place_at(*plate_target)
            objects = robot.objects()
            plate = find(plate, plate_target)
            mug = find(mug, mug.pos[:2])

    robot.grasp(mug)
    robot.place_on(plate)
    if target is not None:
        objects = robot.objects()
        robot.grasp(find(pudding, pudding.pos[:2]))
        robot.place_at(*target)
