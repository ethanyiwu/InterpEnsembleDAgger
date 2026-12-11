def program(robot):
    def find(desc):
        return next((x for x in robot.objects() if x.description == desc), None)

    def in_basket(desc):
        o = find(desc)
        b = next(x for x in robot.objects() if x.category == "basket")
        return (o is not None
                and abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup", "marinara", "pasta sauce", "bbq", "barbecue", "salsa")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]
    for o in targets:
        for _ in range(3):
            try:
                cur = find(o.description) or o
                robot.grasp(cur)
                robot.place_on(basket)
            except PrimitiveError:
                continue
            if in_basket(o.description):
                break
