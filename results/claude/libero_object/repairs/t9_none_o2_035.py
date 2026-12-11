def program(robot):
    def basket_of(objs):
        return next(o for o in objs if o.category == "basket")

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.05)

    keys = ("tomato", "ketchup")
    objs = robot.objects()
    basket = basket_of(objs)
    names = [o.description for o in sorted(
        (o for o in objs if o is not basket and any(k in o.description.lower() for k in keys)),
        key=lambda o: o.size[2])]

    for _ in range(4):
        objs = robot.objects()
        basket = basket_of(objs)
        pending = [o for o in objs if o.description in names and not inside(o, basket)]
        if not pending:
            break
        for d in names:
            o = next((x for x in robot.objects() if x.description == d), None)
            basket = basket_of(robot.objects())
            if o is None or inside(o, basket):
                continue
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
