def program(robot):
    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2
                and o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.02)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup")
    names = [o.description for o in objs
             if o is not basket and any(k in o.description.lower() for k in keys)]
    for name in names:
        for _ in range(4):
            o, b = find(name), find(basket.description) or basket
            if o is None or inside(o, b):
                break
            try:
                robot.grasp(o)
                robot.place_on(b)
            except PrimitiveError:
                continue
