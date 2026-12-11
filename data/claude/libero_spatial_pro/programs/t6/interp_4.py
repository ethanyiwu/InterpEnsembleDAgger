def program(robot):
    objs = robot.objects()
    box = next(o for o in objs if o.category == "cookie_box" or "cookie" in o.description)
    plate = next(o for o in objs if o.category == "plate")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]

    def x_overlap(o):
        return abs(o.pos[0] - box.pos[0]) < (o.size[0] + box.size[0]) / 2

    cands = [b for b in bowls if x_overlap(b)] or bowls
    bowl = min(cands, key=lambda b: (abs(b.pos[1] - box.pos[1]),
                                     math.hypot(b.pos[0] - box.pos[0], b.pos[1] - box.pos[1])))
    robot.grasp(bowl)
    robot.place_on(plate)
