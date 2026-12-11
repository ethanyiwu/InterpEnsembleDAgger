def program(robot):
    def grasp(obj):
        for _ in range(8):
            try:
                robot.grasp(obj)
                return True
            except PrimitiveError:
                pass
        return False

    def plates_in(objects):
        return sorted((o for o in objects if o.category == "plate"),
                      key=lambda o: o.pos[1])

    plates = plates_in(robot.objects())
    middle = (plates[0].pos[1] + plates[-1].pos[1]) / 2
    home_x = robot.gripper_pos()[0]

    for name, side in (("white mug", -1), ("yellow and white mug", 0)):
        origin_x, origin_y, _ = plates[side].pos
        tried = set()
        for attempt in range(12):
            objects = robot.objects()
            current = plates_in(objects)
            plate = current[side]
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == name)
            bottom = mug.pos[2] - mug.size[2] / 2
            top = plate.pos[2] + plate.size[2] / 2
            if abs(bottom - top) < 0.015 and all(
                abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 2
                for i in (0, 1)
            ):
                break

            if attempt % 3 < 2:
                if grasp(mug):
                    if attempt % 3 == 0:
                        robot.place_on(plate)
                    else:
                        robot.place_at(*plate.pos[:2])
                continue

            neighbor_y = current[-2 if side == -1 else 1].pos[1]
            edge = max(middle, neighbor_y) if side == -1 else min(middle, neighbor_y)
            spots = (
                (x, y)
                for fraction in (0.35, 0.50, 0.65, 0.80)
                for y in (edge + fraction * (origin_y - edge),)
                if (y > neighbor_y if side == -1 else y < neighbor_y)
                for dx in (0, 0.10, -0.10, 0.15, -0.15, 0.20, -0.20)
                for x in (origin_x + dx,)
                if (x, y) not in tried and all(
                    abs(x - o.pos[0]) > (plate.size[0] + o.size[0]) / 2 + 0.01
                    or abs(y - o.pos[1]) > (plate.size[1] + o.size[1]) / 2 + 0.01
                    for o in objects if o is not plate
                )
            )
            spot = min(spots, key=lambda p: (p[0] - home_x)**2 + p[1]**2,
                       default=None)
            if spot is not None and grasp(plate):
                tried.add(spot)
                robot.place_at(*spot)
