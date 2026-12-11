def program(robot):
    keys = ("tomato", "ketchup", "bbq", "barbecue", "marinara", "salsa")
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    names = [o.description for o in objs
             if o is not basket and any(k in o.description.lower() for k in keys)]

    def in_basket(name):
        cur = robot.objects()
        b = next(o for o in cur if o.category == "basket")
        o = next((o for o in cur if o.description == name), None)
        return o is not None and abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 \
            and abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2

    for name in names:
        for _ in range(3):
            if in_basket(name):
                break
            o = next(o for o in robot.objects() if o.description == name)
            b = next(o for o in robot.objects() if o.category == "basket")
            try:
                robot.grasp(o)
                robot.place_on(b)
            except PrimitiveError:
                continue
