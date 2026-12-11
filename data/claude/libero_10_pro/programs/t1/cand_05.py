def program(robot):
    objs = robot.objects()

    def pick(pred):
        matches = [o for o in objs if pred(o)]
        return matches[0] if matches else None

    basket = pick(lambda o: o.category.lower() == "basket") or \
             pick(lambda o: "basket" in o.description.lower())
    cream = pick(lambda o: o.category.lower() in ("cream_cheese", "cream cheese")) or \
            pick(lambda o: "cream cheese" in o.description.lower())
    butter = pick(lambda o: o.category.lower() == "butter") or \
             pick(lambda o: "butter" in o.description.lower())

    if basket is None:
        return

    for t in (cream, butter):
        if t is None:
            continue
        for _ in range(3):
            try:
                robot.grasp(t)
            except Exception:
                continue
            robot.place_on(basket)
            break
