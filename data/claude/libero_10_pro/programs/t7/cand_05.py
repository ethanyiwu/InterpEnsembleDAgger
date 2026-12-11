def program(robot):
    objs = robot.objects()

    def pick(pred):
        return next((o for o in objs if pred(o.category.lower(), o.description.lower())), None)

    basket = pick(lambda c, d: c == "basket") or pick(lambda c, d: "basket" in d)
    soup = pick(lambda c, d: "alphabet" in d) or pick(lambda c, d: c == "can" and "soup" in d)
    cheese = pick(lambda c, d: "cheese" in c) or pick(lambda c, d: "cream cheese" in d)

    for item in (soup, cheese):
        if item is None or basket is None:
            continue
        for _ in range(3):
            try:
                robot.grasp(item)
            except Exception:
                continue
            robot.place_on(basket)
            break
