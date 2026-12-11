def program(robot):
    keys = ("tomato", "ketchup", "bbq", "barbecue", "marinara", "salsa")

    def find():
        objs = robot.objects()
        basket = next(o for o in objs if o.category == "basket")
        return objs, basket

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    objs, basket = find()
    names = [o.description for o in objs
             if o is not basket and any(k in o.description.lower() for k in keys)]
    for name in names:
        for _ in range(3):
            objs, basket = find()
            o = next((x for x in objs if x.description == name), None)
            if o is None or in_basket(o, basket):
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
