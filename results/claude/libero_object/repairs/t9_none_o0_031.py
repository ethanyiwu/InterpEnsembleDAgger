def program(robot):
    def basket_of(objs):
        return next(o for o in objs if o.category == "basket")

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2 - 0.01)

    objs = robot.objects()
    basket = basket_of(objs)
    keys = ("tomato", "ketchup")
    names = [o.description for o in objs
             if o is not basket and any(k in o.description.lower() for k in keys)]
    for name in names:
        for _ in range(4):
            cur = robot.objects()
            b = basket_of(cur)
            o = next((x for x in cur if x.description == name), None)
            if o is None or in_basket(o, b):
                break
            try:
                robot.grasp(o)
                robot.place_on(b)
            except PrimitiveError:
                continue
