def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    mug = next(o for o in objs if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objs if "pudding" in o.description.lower())

    def pick(o):
        for _ in range(3):
            try:
                robot.grasp(o)
                return
            except PrimitiveError:
                pass
        robot.grasp(o)

    # Mug first, so moving it cannot knock the pudding out of position.
    pick(mug)
    robot.place_on(plate)

    plate = next(o for o in robot.objects() if o.category == "plate")
    px, py = plate.pos[0], plate.pos[1]
    half_plate = max(plate.size[0], plate.size[1]) / 2
    half_mug = max(mug.size[0], mug.size[1]) / 2
    half_pud = max(pudding.size[0], pudding.size[1]) / 2

    pick(pudding)
    offset = max(half_plate, half_mug) + half_pud + 0.03
    robot.place_at(px, py - offset)
