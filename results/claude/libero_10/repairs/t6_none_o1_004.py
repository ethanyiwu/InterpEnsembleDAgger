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

    def mug_on_plate():
        p, m = find(is_plate), find(is_mug)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2
                and abs(m.pos[1] - p.pos[1]) < p.size[1] / 2
                and m.pos[2] > p.pos[2])

    # Mug first, so moving it cannot knock the pudding out of position.
    for _ in range(3):
        pick(is_mug)
        robot.place_on(find(is_plate))
        if mug_on_plate():
            break

    plate, mug, pudding = find(is_plate), find(is_mug), find(is_pud)
    px = plate.pos[0]
    # Right of plate is -y. Clear both the plate and the mug's actual extent
    # (the mug may sit off-center / its handle may stick out), and allow for
    # the pudding being rotated in the gripper.
    right_edge = min(plate.pos[1] - plate.size[1] / 2,
                     mug.pos[1] - mug.size[1] / 2)
    half_pud = max(pudding.size[0], pudding.size[1]) / 2
    ty = right_edge - half_pud - 0.03

    pick(is_pud)
    robot.place_at(px, ty)
