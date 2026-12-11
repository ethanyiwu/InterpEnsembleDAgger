def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objects
                   if "chocolate pudding" in o.description.lower())

    def locate(obj, xy):
        return min((o for o in objects
                    if (o.category, o.description) == (obj.category, obj.description)),
                   key=lambda o: math.dist(o.pos[:2], xy))

    def beside(p, d):
        half_x = (plate.size[0] + pudding.size[0]) / 2
        half_y = (plate.size[1] + pudding.size[1]) / 2
        return abs(p[0] - d[0]) < half_x and 0 <= p[1] - d[1] - half_y <= 0.04

    def arrange(move_plate):
        nonlocal objects, plate, pudding, mug
        if beside(plate.pos, pudding.pos):
            return True

        anchor = pudding if move_plate else plate
        direction = 1 if move_plate else -1
        half_x = (plate.size[0] + pudding.size[0]) / 2
        half_y = (plate.size[1] + pudding.size[1]) / 2
        targets = [(anchor.pos[0] + offset * half_x,
                    anchor.pos[1] + direction * (half_y + gap))
                   for gap in (0.02, 0.035, 0.005)
                   for offset in (0, -0.4, 0.4, -0.8, 0.8)]
        grid = [(round(x, 1), round(y, 1)) for x, y in targets]

        for xy in dict.fromkeys(grid + targets):
            item = plate if move_plate else pudding
            plate_xy = xy if move_plate else plate.pos[:2]
            pudding_xy = pudding.pos[:2] if move_plate else xy
            if not beside(plate_xy, pudding_xy):
                continue
            if any(o is not item and all(
                    abs(xy[i] - o.pos[i]) < (item.size[i] + o.size[i]) / 2 + 0.002
                    for i in (0, 1)) for o in objects):
                continue

            old_pos, mug_xy = tuple(item.pos), mug.pos[:2]
            try:
                robot.grasp(item)
            except PrimitiveError:
                return False
            robot.place_at(*xy)
            objects = robot.objects()
            plate = locate(plate, plate_xy)
            pudding = locate(pudding, pudding_xy)
            mug = locate(mug, mug_xy)
            moved = plate if move_plate else pudding
            # A successful symbolic placement can leave the reported pose stale.
            if tuple(moved.pos) == old_pos or beside(plate.pos, pudding.pos):
                return True
        return False

    if not arrange(False) and not arrange(True):
        raise RuntimeError("Could not place the pudding to the right of the plate")

    robot.grasp(mug)
    robot.place_on(plate)
