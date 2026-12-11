def program(robot):
    objs = robot.objects()

    def find(cat, word):
        c = [o for o in objs if o.category == cat and word in o.description]
        return c[0] if c else [o for o in objs if o.category == cat][0]

    plate = find("plate", "plate")
    mug = find("mug", "white")
    pudding = [o for o in objs if "pudding" in o.description][0]

    robot.grasp(mug)
    robot.place_on(plate)

    mug_half = max(mug.size[0], mug.size[1]) / 2
    plate_half = plate.size[1] / 2
    pud_half = max(pudding.size[0], pudding.size[1]) / 2
    edge = max(plate_half, mug_half)
    offset = edge + pud_half + 0.04

    robot.grasp(pudding)
    robot.place_at(plate.pos[0], plate.pos[1] - offset)
