def program(robot):
    keys = ("tomato", "ketchup", "bbq", "barbecue", "marinara", "pasta sauce")

    def find(desc=None, cat=None):
        for o in robot.objects():
            if (desc and o.description == desc) or (cat and o.category == cat):
                return o
        return None

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    basket = find(cat="basket")
    targets = [o.description for o in robot.objects()
               if o.category != "basket" and any(k in o.description.lower() for k in keys)]
    for d in targets:
        for _ in range(3):
            o, basket = find(desc=d), find(cat="basket")
            if o is None or in_basket(o, basket):
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
