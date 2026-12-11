def program(robot):
    objs = robot.objects()
    basket = max(objs, key=lambda o: ("basket" in o.description) * 1e6 + o.size[0] * o.size[1] * o.size[2])
    for o in objs:
        if o is basket or not o.description.lower().rstrip().endswith("can"):
            continue
        for _ in range(3):
            try:
                robot.grasp(o)
            except Exception:
                continue
            robot.place_on(basket)
            break
