def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup", "marinara", "pasta sauce", "bbq", "barbecue", "salsa")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]

    def in_basket(desc):
        b = next(o for o in robot.objects() if o.category == "basket")
        o = next((o for o in robot.objects() if o.description == desc), None)
        return o is not None and all(
            abs(o.pos[i] - b.pos[i]) <= b.size[i] / 2 + 0.02 for i in range(2))

    for o in targets:
        for _ in range(3):
            try:
                cur = next((c for c in robot.objects() if c.description == o.description), o)
                robot.grasp(cur)
                robot.place_on(basket)
                if in_basket(o.description):
                    break
            except PrimitiveError:
                continue
