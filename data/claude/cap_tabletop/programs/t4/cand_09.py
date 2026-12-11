def program(robot):
    warm = {"yellow", "orange", "gold", "golden", "amber"}
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "blue" in o.description.lower().split()]
    bowl = bowls[0]
    targets = [o for o in objs
               if o.category == "block" and warm & set(o.description.lower().split())]
    targets.sort(key=lambda o: math.hypot(o.pos[0] - bowl.pos[0], o.pos[1] - bowl.pos[1]))
    for blk in targets:
        for attempt in range(3):
            try:
                robot.grasp(blk)
                robot.place_on(bowl)
                break
            except Exception:
                pass
