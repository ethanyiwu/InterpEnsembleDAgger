def program(robot):
    def words(o):
        return [w.strip(",.-") for w in o.description.lower().replace("-", " ").split()]

    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug" and "red" in words(o)]
    plates = [o for o in objs if o.category == "plate"]
    if not mugs or not plates:
        return

    def purity(o):
        others = [w for w in words(o) if w not in ("red", "mug")]
        return len(others)

    mug = min(mugs, key=purity)
    plate = min(plates, key=lambda p: p.pos[1])

    robot.grasp(mug)
    robot.place_on(plate)
