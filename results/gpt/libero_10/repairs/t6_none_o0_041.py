def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objects
                   if "chocolate pudding" in o.description.lower())

    def beside():
        return (plate.pos[1] - pudding.pos[1] >= (plate.size[1] + pudding.size[1]) / 2
                and abs(plate.pos[0] - pudding.pos[0]) < (plate.size[0] + pudding.size[0]) / 2)

    def try_placement(move_plate):
        nonlocal objects, plate, pudding
        if beside():
            return True

        for gap in (0.02, 0.08, 0.14, 0.005, 0.05, 0.20, 0.03, 0.065):
            for offset in (0, -0.6, 0.6, -0.9, 0.9, -0.3, 0.3):
                item, anchor = (plate, pudding) if move_plate else (pudding, plate)
                dx, dy, _ = item.size
                x = anchor.pos[0] + offset * (anchor.size[0] + dx) / 2
                clearance = (anchor.size[1] + dy) / 2 + gap
                y = anchor.pos[1] + clearance if move_plate else anchor.pos[1] - clearance
                if any(o is not item
                       and abs(x - o.pos[0]) < (dx + o.size[0]) / 2 + 0.002
                       and abs(y - o.pos[1]) < (dy + o.size[1]) / 2 + 0.002
                       for o in objects):
                    continue

                try:
                    robot.grasp(item)
                except PrimitiveError:
                    continue
                robot.place_at(x, y)
                objects = robot.objects()
                moved = min((o for o in objects if o.description == item.description),
                            key=lambda o: math.dist(o.pos[:2], (x, y)))
                if move_plate:
                    plate = moved
                else:
                    pudding = moved
                if beside():
                    return True
        return False

    if not try_placement(False):
        try_placement(True)

    mug = min((o for o in objects if o.description == mug.description),
              key=lambda o: math.dist(o.pos, mug.pos))
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: math.dist(o.pos, plate.pos))
    pudding = min((o for o in objects if o.description == pudding.description),
                  key=lambda o: math.dist(o.pos, pudding.pos))
    if not try_placement(False):
        raise RuntimeError("Could not place the chocolate pudding to the right of the plate")
