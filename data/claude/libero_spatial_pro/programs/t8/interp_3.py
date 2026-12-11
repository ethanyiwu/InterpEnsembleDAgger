def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in objs if o.category == "bowl"]

    def x_overlap(b):
        lo = max(b.pos[0] - b.size[0] / 2, plate.pos[0] - plate.size[0] / 2)
        hi = min(b.pos[0] + b.size[0] / 2, plate.pos[0] + plate.size[0] / 2)
        return hi - lo

    def y_gap(b):
        return abs(b.pos[1] - plate.pos[1]) - (b.size[1] + plate.size[1]) / 2

    lateral = [b for b in bowls if x_overlap(b) > 0]
    if lateral:
        target = min(lateral, key=lambda b: (y_gap(b), -x_overlap(b)))
    else:
        target = min(bowls, key=lambda b: math.hypot(b.pos[0] - plate.pos[0], b.pos[1] - plate.pos[1]))

    robot.grasp(target)
    robot.place_on(plate)
