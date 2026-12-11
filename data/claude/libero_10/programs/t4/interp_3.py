def program(robot):
    objs = robot.objects()
    plates = [o for o in objs if o.category == "plate"]
    mugs = [o for o in objs if o.category == "mug"]

    def find_mug(desc):
        exact = [m for m in mugs if m.description == desc]
        return exact[0] if exact else None

    def side_plate(sign):
        side = [p for p in plates if p.pos[1] * sign > 0]
        pool = side if side else plates
        return max(pool, key=lambda p: p.pos[1] * sign)

    left_plate = side_plate(1)
    right_plate = side_plate(-1)
    if left_plate is right_plate:
        others = [p for p in plates if p is not left_plate]
        right_plate = min(others, key=lambda p: p.pos[1])

    def move(mug, plate):
        for _ in range(3):
            try:
                robot.grasp(mug)
                break
            except PrimitiveError:
                continue
        robot.place_on(plate)

    move(find_mug("white mug"), left_plate)
    move(find_mug("yellow and white mug"), right_plate)
