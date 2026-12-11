def program(robot):
    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] < b.pos[2] + b.size[2] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup", "bbq", "barbecue", "marinara", "pasta sauce", "salsa")
    targets = [o.description for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]
    for d in targets:
        for _ in range(4):
            o, b = find(d), find(basket.description) or basket
            if o is None or in_basket(o, b):
                break
            try:
                robot.grasp(o)
                robot.place_on(b)
            except PrimitiveError:
                pass
            o, b = find(d), find(basket.description) or basket
            if o is not None and in_basket(o, b):
                break
