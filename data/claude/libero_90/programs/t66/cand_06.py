def program(robot):
    objs = robot.objects()
    mug = max((o for o in objs if o.category == "mug"),
              key=lambda o: ("red" in o.description.lower().split(), -len(o.description)))
    plate = sorted((o for o in objs if o.category == "plate"), key=lambda o: o.pos[1])[0]
    for attempt in range(3):
        try:
            robot.grasp(mug)
            break
        except Exception:
            fresh = [o for o in robot.objects() if o.category == "mug" and o.description == mug.description]
            if fresh:
                mug = fresh[0]
    robot.place_on(plate)
