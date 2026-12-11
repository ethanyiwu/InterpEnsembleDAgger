def program(robot):
    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] < b.pos[2] + b.size[2] / 2 + o.size[2])

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    names = [o.description for o in objs
             if o is not basket and any(k in o.description.lower() for k in ("tomato", "ketchup"))]
    for name in names:
        for _ in range(5):
            o, b = find(name), find(basket.description)
            if o is None or b is None or in_basket(o, b):
                break
            try:
                robot.grasp(o)
                robot.place_on(b)
            except PrimitiveError:
                continue
