def program(robot):
    objs = robot.objects()

    def is_red_mug(o):
        words = o.description.lower().replace("-", " ").split()
        return o.category == "mug" and "red" in words

    candidates = [o for o in objs if is_red_mug(o)]
    if not candidates:
        candidates = [o for o in objs if o.category == "mug"]
    mug = candidates[0]

    plates = sorted((o for o in objs if o.category == "plate"), key=lambda o: o.pos[1])
    target = plates[-1]

    for attempt in range(3):
        try:
            robot.grasp(mug)
            break
        except Exception:
            if attempt == 2:
                raise
            fresh = [o for o in robot.objects() if is_red_mug(o)]
            if fresh:
                mug = min(fresh, key=lambda o: math.dist(o.pos[:2], mug.pos[:2]))
    robot.place_on(target)
