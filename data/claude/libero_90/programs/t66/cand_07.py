def program(robot):
    objs = robot.objects()

    def is_red_mug(o):
        return o.category == "mug" and "red" in o.description.lower().split()

    candidates = [o for o in objs if is_red_mug(o)]
    if not candidates:
        candidates = [o for o in objs if "red" in o.description.lower()]
    mug = candidates[0]

    plates = sorted((o for o in objs if o.category == "plate"), key=lambda o: o.pos[1])
    target = plates[0]

    for attempt in range(3):
        try:
            robot.grasp(mug)
            break
        except Exception:
            fresh = [o for o in robot.objects() if is_red_mug(o)]
            if fresh:
                mug = fresh[0]
            if attempt == 2:
                raise
    robot.place_on(target)
