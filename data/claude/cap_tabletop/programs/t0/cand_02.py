def program(robot):
    warm = {"red", "orange", "yellow", "pink"}
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "gray" in o.description.split())
    for o in objs:
        if o.category == "block" and warm & set(o.description.lower().split()):
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(bowl)
                    break
                except Exception:
                    pass
