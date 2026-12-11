def program(robot):
    objs = robot.objects()
    def score(o):
        d = o.description.lower()
        return ("red" in d.split()) * 2 + ("red" in d)
    mugs = sorted((o for o in objs if o.category == "mug"), key=score, reverse=True)
    target = mugs[0]
    plates = sorted((o for o in objs if o.category == "plate"), key=lambda o: o.pos[1])
    plate = plates[0]
    for attempt in range(3):
        try:
            robot.grasp(target)
            break
        except Exception:
            fresh = [o for o in robot.objects() if o.category == "mug"]
            target = min(fresh, key=lambda o: (-score(o), math.dist(o.pos, target.pos)))
    robot.place_on(plate)
