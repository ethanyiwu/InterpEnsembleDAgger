def program(robot):
    keys = ("tomato", "ketchup", "marinara", "pasta sauce")

    def find(desc=None, cat=None):
        for o in robot.objects():
            if (desc is not None and o.description == desc) or (cat is not None and o.category == cat):
                return o
        return None

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2)

    basket = find(cat="basket")
    descs = [o.description for o in robot.objects()
             if o.category != "basket" and any(k in o.description.lower() for k in keys)]
    for d in descs:
        for _ in range(4):
            o, basket = find(desc=d), find(cat="basket")
            if o is None or in_basket(o, basket):
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
