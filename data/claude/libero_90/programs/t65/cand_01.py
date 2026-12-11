def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug" and "red" in o.description.lower()]
    if not mugs:
        mugs = [o for o in objs if o.category == "mug"]
    mug = mugs[0]
    plates = [o for o in objs if o.category == "plate"]
    left = max(plates, key=lambda p: p.pos[1])
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except Exception:
            mug = next(o for o in robot.objects() if o.description == mug.description)
    robot.place_on(left)
