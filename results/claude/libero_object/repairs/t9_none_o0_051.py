def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup", "marinara", "bbq", "barbecue", "salsa", "pasta sauce")
    targets = [o.description for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o):
        b = next(x for x in robot.objects() if x.category == "basket")
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 + 0.02 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 + 0.02)

    for desc in targets:
        for _ in range(3):
            o = find(desc)
            if o is None or in_basket(o):
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
