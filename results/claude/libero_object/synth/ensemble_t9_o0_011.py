def program(robot):
    objs = robot.objects()
    b = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "alphabet soup", "ketchup")
    targets = sorted((o for o in objs if o.category != "basket" and
                      any(k in o.description.lower() for k in keys)),
                     key=lambda o: o.description)
    for o in targets:
        try:
            robot.grasp(o)
            robot.place_on(b)
        except Exception:
            continue
