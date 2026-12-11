def program(robot):
    keys = ("tomato", "ketchup", "marinara", "pasta sauce")

    def is_target(o):
        return o.category != "basket" and any(k in o.description.lower() for k in keys)

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2
                and o.pos[2] > b.pos[2] - b.size[2] / 2)

    basket = next(o for o in robot.objects() if o.category == "basket")
    descs = [o.description for o in robot.objects() if is_target(o)]
    for d in descs:
        for _ in range(4):
            o = find(d)
            basket = next(b for b in robot.objects() if b.category == "basket")
            if o is None or in_basket(o, basket):
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
