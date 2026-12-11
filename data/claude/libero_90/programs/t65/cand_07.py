def program(robot):
    objs = robot.objects()
    red = [o for o in objs if "red" in o.description.lower().split()]
    mug = next((o for o in red if "mug" in o.description.lower() or o.category == "mug"), red[0])
    plates = sorted((o for o in objs if "plate" in o.category), key=lambda o: o.pos[1])
    target = plates[-1]
    for attempt in range(3):
        try:
            robot.grasp(mug)
            break
        except Exception:
            if attempt == 2:
                raise
            cands = [o for o in robot.objects() if o.description == mug.description]
            if cands:
                mug = min(cands, key=lambda o: math.dist(o.pos, mug.pos))
    robot.place_on(target)
