def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket and
             ("tomato" in o.description.lower() or "ketchup" in o.description.lower())]
    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except Exception:
                continue
