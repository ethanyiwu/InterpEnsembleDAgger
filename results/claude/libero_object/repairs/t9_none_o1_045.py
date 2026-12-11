def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup", "marinara", "pasta sauce", "salsa", "alphabet soup",
            "bbq", "barbecue")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]

    def in_basket(desc):
        b = next(o for o in robot.objects() if o.category == "basket")
        cur = next((o for o in robot.objects() if o.description == desc), None)
        if cur is None:
            return False
        return (abs(cur.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(cur.pos[1] - b.pos[1]) < b.size[1] / 2)

    for o in targets:
        for _ in range(3):
            try:
                cur = next(x for x in robot.objects() if x.description == o.description)
                b = next(x for x in robot.objects() if x.category == "basket")
                robot.grasp(cur)
                robot.place_on(b)
            except PrimitiveError:
                continue
            if in_basket(o.description):
                break
