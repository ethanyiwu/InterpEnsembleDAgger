def program(robot):
    def overlaps(x, y, item, other, margin):
        return all(abs(p - q) < (a + b) / 2 + margin
                   for p, q, a, b in zip((x, y), other.pos, item.size, other.size))

    for attempt in range(4):
        objects = robot.objects()
        mug = next(o for o in objects
                   if o.category == "mug" and "red" in o.description.lower().split())
        plates = sorted((o for o in objects if o.category == "plate"),
                        key=lambda o: o.pos[1], reverse=True)
        plate = plates[0]
        px, py, pz = plate.pos
        mx, my, mz = mug.pos
        if (abs(mx - px) <= plate.size[0] / 2
                and abs(my - py) <= plate.size[1] / 2
                and mz - mug.size[2] / 2 >= pz):
            return

        if attempt == 3:
            plate = plates[1] if len(plates) > 1 else plate
        elif attempt:
            obstacles = objects + robot.fixtures()
            for item in objects:
                if item is mug or item.category == "plate":
                    continue
                if not overlaps(px, py, plate, item, 0.05):
                    continue
                spot = next(((a.pos[0], b.pos[1]) for a in objects for b in objects
                             if all(o is item or not overlaps(
                                 a.pos[0], b.pos[1], item, o, 0.05 if o is plate else 0.01)
                                    for o in obstacles)), None)
                if spot is not None:
                    try:
                        robot.grasp(item)
                    except PrimitiveError:
                        continue
                    robot.place_at(*spot)
                    break

        try:
            robot.grasp(mug)
        except PrimitiveError:
            continue
        robot.place_on(plate)
