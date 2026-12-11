def program(robot):
    objs = robot.objects()
    basket = max((o for o in objs if "basket" in o.category.lower()),
                 key=lambda o: o.size[0] * o.size[1])
    words = ("tomato", "ketchup", "marinara", "salsa")
    targets = sorted(
        (o for o in objs
         if o is not basket and any(w in (o.description + " " + o.category).lower() for w in words)),
        key=lambda o: math.hypot(o.pos[0] - basket.pos[0], o.pos[1] - basket.pos[1]))
    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except Exception:
                pass
