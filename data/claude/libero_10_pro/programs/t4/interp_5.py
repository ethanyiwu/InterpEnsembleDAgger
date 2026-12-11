def program(robot):
    objs = robot.objects()
    plates = sorted([o for o in objs if o.category == "plate"], key=lambda p: p.pos[1])
    right_plate, left_plate = plates[0], plates[-1]
    mugs = [o for o in objs if o.category == "mug"]

    def dist(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    def pick(desc, plate, exclude=None):
        cands = [m for m in mugs if m.description.strip().lower() == desc and m is not exclude]
        if not cands:
            cands = [m for m in mugs if desc in m.description.lower() and m is not exclude]
        return min(cands, key=lambda m: dist(m, plate))

    white = pick("white mug", left_plate)
    yw = pick("yellow and white mug", right_plate, exclude=white)

    for mug, plate in ((white, left_plate), (yw, right_plate)):
        robot.grasp(mug)
        robot.place_on(plate)
