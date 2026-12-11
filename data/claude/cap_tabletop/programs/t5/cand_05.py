def program(robot):
    warm = {"yellow", "orange", "gold", "golden", "amber"}
    objs = robot.objects()
    bowl = [o for o in objs if set(o.description.lower().split()) >= {"blue", "bowl"}][0]
    targets = [o for o in objs
               if "block" in o.description.lower()
               and warm & set(o.description.lower().split())]
    for t in targets:
        for attempt in range(3):
            try:
                robot.grasp(t)
                robot.place_on(bowl)
                break
            except Exception:
                pass
