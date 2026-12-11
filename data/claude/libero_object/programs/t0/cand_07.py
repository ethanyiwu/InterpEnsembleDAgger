def program(robot):
    objs = robot.objects()
    basket = min((o for o in objs if "basket" in (o.category + " " + o.description).lower()),
                 key=lambda o: o.size[0] * o.size[1], default=None)
    if basket is None:
        return
    sauce_words = {"sauce", "sauces", "ketchup", "dressing", "bbq", "barbecue", "mayo", "mayonnaise", "mustard"}
    def is_sauce(o):
        words = set(o.description.lower().replace("-", " ").split()) | {o.category.lower()}
        return o is not basket and bool(words & sauce_words)
    remaining = [o for o in objs if is_sauce(o)]
    while remaining:
        g = robot.gripper_pos()
        s = min(remaining, key=lambda o: math.hypot(o.pos[0] - g[0], o.pos[1] - g[1]))
        remaining.remove(s)
        for _ in range(3):
            try:
                robot.grasp(s)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
