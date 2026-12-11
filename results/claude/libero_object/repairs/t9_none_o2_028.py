def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup", "bbq", "barbecue", "marinara", "salsa")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]

    def in_basket(desc):
        cur = robot.objects()
        b = next(o for o in cur if o.category == "basket")
        o = next((o for o in cur if o.description == desc), None)
        if o is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    for t in targets:
        for _ in range(3):
            o = next((x for x in robot.objects() if x.description == t.description), t)
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
            if in_basket(t.description):
                break
