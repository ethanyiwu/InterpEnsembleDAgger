def program(robot):
    objs = robot.objects()

    def find(pred):
        for o in objs:
            if pred(o):
                return o
        return None

    basket = find(lambda o: o.category == "basket" or "basket" in o.description.lower())
    soup = find(lambda o: "alphabet" in o.description.lower())
    cheese = find(lambda o: o.category == "cream_cheese" or "cream cheese" in o.description.lower())

    for target in (soup, cheese):
        if target is None or basket is None:
            continue
        for _ in range(3):
            try:
                robot.grasp(target)
                robot.place_on(basket)
                break
            except Exception:
                continue
