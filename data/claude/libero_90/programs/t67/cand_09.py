def program(robot):
    objs = robot.objects()

    def score(o):
        words = o.description.lower().replace("-", " ").split()
        if o.category != "mug" or "white" not in words:
            return -1
        # prefer descriptions with no other color words, e.g. "white mug" over "yellow and white mug"
        return 10 - len([w for w in words if w not in ("white", "mug")])

    mug = max(objs, key=score)
    plates = sorted((o for o in objs if o.category == "plate"), key=lambda o: -o.pos[1])
    target = plates[0]

    for attempt in range(3):
        try:
            robot.grasp(mug)
            break
        except Exception:
            if attempt == 2:
                raise
    robot.place_on(target)
