def program(robot):
    keys = ("tomato", "ketchup", "bbq", "barbecue", "marinara", "salsa")
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]

    def in_basket(desc):
        b = next(x for x in robot.objects() if x.category == "basket")
        cur = next((x for x in robot.objects() if x.description == desc), None)
        if cur is None:
            return False
        return (abs(cur.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(cur.pos[1] - b.pos[1]) <= b.size[1] / 2)

    for o in targets:
        for _ in range(3):
            try:
                cur = next((x for x in robot.objects() if x.description == o.description), o)
                robot.grasp(cur)
                robot.place_on(basket)
            except PrimitiveError:
                continue
            if in_basket(o.description):
                break
