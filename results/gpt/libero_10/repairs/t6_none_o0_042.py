def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objects
                   if "chocolate pudding" in o.description.lower())

    def destinations(item, anchor, direction, ignore_mug=False):
        half_x = (item.size[0] + anchor.size[0]) / 2
        half_y = (item.size[1] + anchor.size[1]) / 2
        if ignore_mug:
            half_y = (item.size[1] + max(anchor.size[1], mug.size[1])) / 2

        for gap in (0.06, 0.08, 0.02, 0.14, 0.005, 0.05, 0.20, 0.03, 0.065):
            y = anchor.pos[1] + direction * (half_y + gap)
            for offset in (0, -0.3, 0.3, -0.6, 0.6, -0.9, 0.9):
                x = anchor.pos[0] + offset * half_x
                if all(o is item or (ignore_mug and o is mug)
                       or abs(x - o.pos[0]) >= (item.size[0] + o.size[0]) / 2 + 0.002
                       or abs(y - o.pos[1]) >= (item.size[1] + o.size[1]) / 2 + 0.002
                       for o in objects):
                    yield x, y

    beside = (
        plate.pos[1] - pudding.pos[1] >= (plate.size[1] + pudding.size[1]) / 2
        and abs(plate.pos[0] - pudding.pos[0]) < (plate.size[0] + pudding.size[0]) / 2
    )

    target = None
    if not beside:
        target = next(destinations(pudding, plate, -1, ignore_mug=True), None)
        if target is None:
            plate_target = next(destinations(plate, pudding, 1), None)
            if plate_target is None:
                raise RuntimeError("No clear placement beside the plate")
            robot.grasp(plate)
            robot.place_at(*plate_target)
            objects = robot.objects()
            plate = min((o for o in objects if o.description == plate.description),
                        key=lambda o: math.dist(o.pos[:2], plate_target))
            mug = min((o for o in objects if o.description == mug.description),
                      key=lambda o: math.dist(o.pos, mug.pos))

    robot.grasp(mug)
    robot.place_on(plate)
    if target is not None:
        objects = robot.objects()
        pudding = min((o for o in objects if o.description == pudding.description),
                      key=lambda o: math.dist(o.pos, pudding.pos))
        robot.grasp(pudding)
        robot.place_at(*target)
