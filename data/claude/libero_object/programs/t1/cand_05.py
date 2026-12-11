def program(robot):
    objs = robot.objects()
    basket = min((o for o in objs if "basket" in (o.category + " " + o.description).lower()),
                 key=lambda o: o.size[0] * o.size[1], default=None)
    if basket is None:
        return
    sauce_words = {"sauce", "ketchup", "dressing", "bbq", "barbecue", "mayo", "mayonnaise", "mustard"}

    def is_sauce(o):
        words = set(o.description.lower().replace("-", " ").split()) | {o.category.lower()}
        return o is not basket and bool(words & sauce_words)

    gx, gy, _ = robot.gripper_pos()
    remaining = [o for o in objs if is_sauce(o)]
    while remaining:
        s = min(remaining, key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
        remaining.remove(s)
        for _ in range(3):
            try:
                robot.grasp(s)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            gx, gy, _ = robot.gripper_pos()
            break
