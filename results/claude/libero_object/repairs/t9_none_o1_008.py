def program(robot):
    keys = ("tomato", "ketchup", "bbq", "barbecue", "marinara", "pasta sauce", "salsa")

    def scene():
        objs = robot.objects()
        basket = next(o for o in objs if o.category == "basket")
        targets = [o for o in objs
                   if o is not basket and any(k in o.description.lower() for k in keys)]
        return basket, targets

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] < b.pos[2] + b.size[2] / 2 + o.size[2] / 2)

    for _ in range(4):
        basket, targets = scene()
        pending = sorted([o for o in targets if not inside(o, basket)],
                         key=lambda o: o.size[2])
        if not pending:
            break
        for o in pending:
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(basket)
                    break
                except PrimitiveError:
                    continue
