def program(robot):
    objs = robot.objects()
    baskets = [o for o in objs if "basket" in (o.category + " " + o.description).lower()]
    if not baskets:
        return
    basket = baskets[0]

    def is_tomato(o):
        words = set(o.description.lower().replace("-", " ").split())
        return o is not basket and bool(words & {"tomato", "tomatoes", "ketchup"})

    gx, gy, _ = robot.gripper_pos()
    pending = sorted((o for o in objs if is_tomato(o)),
                     key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    for o in pending:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
