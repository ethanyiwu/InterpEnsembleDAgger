def program(robot):
    keys = ("tomato", "ketchup", "bbq", "barbecue", "marinara", "pasta sauce", "salsa")

    def scene():
        objs = robot.objects()
        b = next(o for o in objs if o.category == "basket")
        return objs, b

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.02)

    objs, basket = scene()
    names = [o.description for o in objs
             if o is not basket and any(k in o.description.lower() for k in keys)]
    # place shorter items first so tall ones don't block or knock them out
    names.sort(key=lambda d: next(o for o in objs if o.description == d).size[2])

    for _ in range(3):
        for d in names:
            objs, basket = scene()
            o = next((x for x in objs if x.description == d), None)
            if o is None or inside(o, basket):
                continue
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
        objs, basket = scene()
        if all(inside(x, basket) for x in objs if x.description in names):
            break
