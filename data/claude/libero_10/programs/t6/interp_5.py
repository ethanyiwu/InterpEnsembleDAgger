def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    mugs = [o for o in objs if o.category == "mug"]

    def whiteness(o):
        d = o.description.lower()
        if d == "white mug" or "white" in d.split():
            return 0
        light = ["white", "ivory", "cream", "beige", "light", "pale", "silver", "grey", "gray", "yellow"]
        for i, w in enumerate(light):
            if w in d:
                return i + 1
        dark = ["black", "dark", "brown"]
        if any(w in d for w in dark):
            return 100
        return 50

    mug = min(mugs, key=whiteness)
    pudding = next((o for o in objs if "pudding" in o.description.lower()),
                   next(o for o in objs if "chocolate" in o.description.lower()))

    robot.grasp(mug)
    robot.place_on(plate)

    px, py, _ = plate.pos
    offset = plate.size[1] / 2 + pudding.size[1] / 2 + 0.06
    robot.grasp(pudding)
    robot.place_at(px, py - offset)
