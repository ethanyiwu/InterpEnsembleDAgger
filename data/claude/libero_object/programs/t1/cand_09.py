def program(robot):
    objs = robot.objects()
    basket = max((o for o in objs if "basket" in o.description.lower() or o.category == "basket"),
                 key=lambda o: o.size[0] * o.size[1] * o.size[2])
    condiments = {"sauce", "ketchup", "dressing", "bbq", "mayo", "mayonnaise", "mustard"}
    def is_sauce(o):
        words = set(o.description.lower().replace("-", " ").split())
        return o is not basket and bool(words & condiments)
    bx, by = basket.pos[0], basket.pos[1]
    targets = sorted(filter(is_sauce, objs),
                     key=lambda o: math.hypot(o.pos[0] - bx, o.pos[1] - by))
    for t in targets:
        held = False
        for _ in range(3):
            try:
                robot.grasp(t)
                held = True
                break
            except PrimitiveError:
                pass
        if held:
            robot.place_on(basket)
