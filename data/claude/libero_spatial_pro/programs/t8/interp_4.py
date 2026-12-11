def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    bowl_like = ("bowl", "ramekin", "cup")
    dark_words = ("black", "dark", "charcoal", "ebony")

    def is_bowl_like(o):
        return any(b in o.category.lower() or b in o.description.lower() for b in bowl_like)

    def is_dark(o):
        return any(w in o.description.lower() for w in dark_words)

    cands = [o for o in objs if o is not plate and is_bowl_like(o) and is_dark(o)]
    if not cands:
        cands = [o for o in objs if o is not plate and o.category == "bowl"]

    def dist(o):
        return math.hypot(o.pos[0] - plate.pos[0], o.pos[1] - plate.pos[1])

    target = min(cands, key=dist)
    robot.grasp(target)
    robot.place_on(plate)
