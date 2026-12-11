def program(robot):
    objs = robot.objects()

    def pick(pred):
        return next((o for o in objs if pred(o)), None)

    basket = pick(lambda o: o.category == "basket") or pick(lambda o: "basket" in o.description.lower())
    soup = pick(lambda o: o.category == "can" and "alphabet" in o.description.lower()) \
        or pick(lambda o: "soup" in o.description.lower())
    cheese = pick(lambda o: "cheese" in o.category.lower() or "cheese" in o.description.lower())

    for item in sorted([x for x in (soup, cheese) if x],
                       key=lambda o: math.dist(o.pos, robot.gripper_pos())):
        for _ in range(3):
            try:
                robot.grasp(item)
            except Exception:
                continue
            robot.place_on(basket)
            break
