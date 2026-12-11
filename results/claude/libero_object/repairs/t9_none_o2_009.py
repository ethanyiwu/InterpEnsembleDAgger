def program(robot):
    keys = ("tomato", "ketchup", "bbq", "barbecue", "marinara", "pasta sauce", "salsa")
    basket = next(o for o in robot.objects() if o.category == "basket")

    def in_basket(desc):
        o = next((o for o in robot.objects() if o.description == desc), None)
        if o is None:
            return False
        b = next(b for b in robot.objects() if b.category == "basket")
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    targets = [o for o in robot.objects()
               if o.category != "basket" and any(k in o.description.lower() for k in keys)]
    for o in targets:
        for _ in range(3):
            try:
                cur = next(c for c in robot.objects() if c.description == o.description)
                robot.grasp(cur)
                robot.place_on(basket)
            except PrimitiveError:
                continue
            if in_basket(o.description):
                break
