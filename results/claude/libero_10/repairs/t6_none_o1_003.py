def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()

    def pick(pred):
        for _ in range(3):
            try:
                robot.grasp(find(pred))
                return
            except PrimitiveError:
                pass
        robot.grasp(find(pred))

    # Mug first, so moving it cannot knock the pudding out of position.
    pick(is_mug)
    robot.place_on(find(is_plate))

    plate, mug, pudding = find(is_plate), find(is_mug), find(is_pud)
    px, py = plate.pos[0], plate.pos[1]
    # Right of plate is -y; use y-extents so the pudding stays close to the plate.
    half_plate_y = plate.size[1] / 2
    half_mug_y = mug.size[1] / 2
    half_pud_y = pudding.size[1] / 2
    offset = max(half_plate_y, half_mug_y) + half_pud_y + 0.02

    pick(is_pud)
    robot.place_at(px, py - offset)
