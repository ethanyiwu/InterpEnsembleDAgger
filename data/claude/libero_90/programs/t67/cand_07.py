def program(robot):
    objs = robot.objects()

    def score(o):
        words = o.description.lower().replace("-", " ").split()
        if "white" not in words:
            return 100
        # prefer descriptions with no other colors/qualifiers besides "white" and "mug"
        return len([w for w in words if w not in ("white", "mug")])

    mugs = [o for o in objs if o.category == "mug" or "mug" in o.description.lower()]
    mug = sorted(mugs, key=score)[0]

    plates = sorted((o for o in objs if o.category == "plate"), key=lambda o: o.pos[1])
    target = plates[-1]

    for attempt in range(3):
        try:
            robot.grasp(mug)
            break
        except Exception:
            if attempt == 2:
                raise
    robot.place_on(target)
