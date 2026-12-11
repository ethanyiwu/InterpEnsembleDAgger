def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug" and "red" in o.description.lower().split()]
    if not mugs:
        mugs = [o for o in objs if o.category == "mug" and "red" in o.description.lower()]

    def redness(o):
        words = [w for w in o.description.lower().replace(",", " ").split() if w not in ("mug", "and", "with")]
        n = max(len(words), 1)
        idx = words.index("red") if "red" in words else n
        return (1.0 / n, -idx)

    mug = max(mugs, key=redness)
    plate = max((o for o in objs if o.category == "plate"), key=lambda p: p.pos[1])
    robot.grasp(mug)
    robot.place_on(plate)
