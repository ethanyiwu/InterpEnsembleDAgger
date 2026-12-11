def program(robot):
    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    keys = ("tomato", "ketchup", "bbq", "barbecue", "marinara", "salsa")
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    names = [o.description for o in objs
             if o is not basket and any(k in o.description.lower() for k in keys)]
    for name in names:
        for _ in range(3):
            cur = {o.description: o for o in robot.objects()}
            o, b = cur[name], cur.get(basket.description, basket)
            if inside(o, b):
                break
            try:
                robot.grasp(o)
                robot.place_on(b)
            except PrimitiveError:
                continue
