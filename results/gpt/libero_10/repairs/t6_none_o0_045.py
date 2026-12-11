def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    def locate(obj, xy):
        return min((o for o in objects
                    if (o.category, o.description) == (obj.category, obj.description)),
                   key=lambda o: math.dist(o.pos[:2], xy))

    def beside(p, d):
        gap = p[1] - d[1] - (plate.size[1] + pudding.size[1]) / 2
        return (0 <= gap <= 0.04
                and abs(p[0] - d[0]) < (plate.size[0] + pudding.size[0]) / 2)

    def arrange(move_plate):
        nonlocal objects, plate, pudding, mug
        if beside(plate.pos, pudding.pos):
            return True

        anchor = pudding if move_plate else plate
        half_x = (plate.size[0] + pudding.size[0]) / 2
        half_y = (plate.size[1] + pudding.size[1]) / 2
        candidates = [
            (anchor.pos[0] + offset * half_x,
             anchor.pos[1] + (1 if move_plate else -1) * (half_y + gap))
            for gap in (0.02, 0.035, 0.005)
            for offset in (0, -0.4, 0.4, -0.8, 0.8)
        ]
        grid = [(round(x, 1), round(y, 1)) for x, y in candidates]
        for x, y in dict.fromkeys(grid + candidates):
            item = plate if move_plate else pudding
            plate_xy = (x, y) if move_plate else plate.pos[:2]
            pudding_xy = pudding.pos[:2] if move_plate else (x, y)
            if not beside(plate_xy, pudding_xy):
                continue
            if any(o is not item
                   and abs(x - o.pos[0]) < (item.size[0] + o.size[0]) / 2 + 0.002
                   and abs(y - o.pos[1]) < (item.size[1] + o.size[1]) / 2 + 0.002
                   for o in objects):
                continue
            mug_xy = mug.pos[:2]
            try:
                robot.grasp(item)
            except PrimitiveError:
                return False
            robot.place_at(x, y)
            objects = robot.objects()
            plate = locate(plate, plate_xy)
            pudding = locate(pudding, pudding_xy)
            mug = locate(mug, mug_xy)
            if beside(plate.pos, pudding.pos):
                return True
        return False

    if not arrange(False):
        arrange(True)

    plate_xy, pudding_xy = plate.pos[:2], pudding.pos[:2]
    robot.grasp(mug)
    robot.place_on(plate)
    objects = robot.objects()
    plate = locate(plate, plate_xy)
    pudding = locate(pudding, pudding_xy)
    mug = locate(mug, plate.pos[:2])

    if not arrange(False):
        raise RuntimeError("Could not place the pudding to the right of the plate")
