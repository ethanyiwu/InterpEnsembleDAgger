def program(robot):
    keys = ("tomato", "ketchup")

    def scene():
        objs = robot.objects()
        basket = next(o for o in objs if o.category == "basket")
        return objs, basket

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    objs, basket = scene()
    names = [o.description for o in objs
             if o is not basket and any(k in o.description.lower() for k in keys)]
    # place shorter items first so taller ones don't get knocked out
    names.sort(key=lambda d: next(o for o in objs if o.description == d).size[2])

    for _ in range(4):
        objs, basket = scene()
        pending = [o for o in objs if o.description in names and not in_basket(o, basket)]
        if not pending:
            break
        pending.sort(key=lambda o: names.index(o.description))
        for o in pending:
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(basket)
                    break
                except PrimitiveError:
                    continue
