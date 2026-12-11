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

    def beside():
        gap = plate.pos[1] - pudding.pos[1] - (plate.size[1] + pudding.size[1]) / 2
        return (0 <= gap <= 0.04
                and abs(plate.pos[0] - pudding.pos[0]) < (plate.size[0] + pudding.size[0]) / 2)

    def move_beside(move_plate, gaps, verify=True):
        nonlocal objects, plate, pudding, mug
        for gap in gaps:
            item, anchor = (plate, pudding) if move_plate else (pudding, plate)
            half_x = (plate.size[0] + pudding.size[0]) / 2
            half_y = (max(plate.size[1], mug.size[1]) + pudding.size[1]) / 2
            y = anchor.pos[1] + (1 if move_plate else -1) * (half_y + gap)
            for offset in (0, -0.3, 0.3, -0.6, 0.6, -0.9, 0.9):
                x = anchor.pos[0] + offset * half_x
                if any(o is not item
                       and abs(x - o.pos[0]) < (item.size[0] + o.size[0]) / 2 + 0.002
                       and abs(y - o.pos[1]) < (item.size[1] + o.size[1]) / 2 + 0.002
                       for o in objects):
                    continue
                robot.grasp(item)
                robot.place_at(x, y)
                objects = robot.objects()
                plate = locate(plate, (x, y) if move_plate else plate.pos[:2])
                pudding = locate(pudding, pudding.pos[:2] if move_plate else (x, y))
                mug = locate(mug, mug.pos[:2])
                if not verify or beside():
                    return True
                break
        return False

    gaps = (0.035, 0.02, 0.005, 0.05, 0.06, 0.065, 0.08)
    if not beside() and not move_beside(False, gaps):
        move_beside(True, gaps + (0.14, 0.20))

    robot.grasp(mug)
    robot.place_on(plate)
    objects = robot.objects()
    plate = locate(plate, plate.pos[:2])
    pudding = locate(pudding, pudding.pos[:2])
    mug = locate(mug, plate.pos[:2])

    if not beside() and not move_beside(False, gaps):
        if not move_beside(False, gaps + (0.14, 0.20), verify=False):
            raise RuntimeError("No clear placement to the right of the plate")
