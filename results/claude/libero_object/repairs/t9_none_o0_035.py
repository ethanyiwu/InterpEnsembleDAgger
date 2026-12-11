def program(robot):
    keys = ("tomato", "ketchup", "marinara")

    def find_basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2)

    basket = find_basket()
    names = [o.description for o in robot.objects()
             if o is not basket and o.category != "basket"
             and any(k in o.description.lower() for k in keys)]
    for name in names:
        for _ in range(4):
            basket = find_basket()
            cur = [o for o in robot.objects() if o.description == name]
            if not cur:
                break
            o = min(cur, key=lambda c: math.dist(c.pos[:2], basket.pos[:2]))
            if in_basket(o, basket) and o.pos[2] > basket.pos[2] - basket.size[2] / 2:
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
