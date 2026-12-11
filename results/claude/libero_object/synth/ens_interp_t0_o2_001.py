def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("sauce", "ketchup")
    sauces = [o for o in objs if o is not basket and any(k in o.description.lower() for k in keys)]
    sauces.sort(key=lambda o: -math.hypot(o.pos[0] - basket.pos[0], o.pos[1] - basket.pos[1]))
    for s in sauces:
        for _ in range(3):
            try:
                robot.grasp(s)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(basket)
