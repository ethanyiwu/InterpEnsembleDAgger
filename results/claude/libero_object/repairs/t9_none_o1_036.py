def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup", "marinara", "pasta sauce", "bbq", "barbecue")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]

    def in_basket(desc):
        b = next(o for o in robot.objects() if o.category == "basket")
        o = next((o for o in robot.objects() if o.description == desc), None)
        return o is not None and \
            abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and \
            abs(o.pos[1] - b.pos[1]) < b.size[1] / 2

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
