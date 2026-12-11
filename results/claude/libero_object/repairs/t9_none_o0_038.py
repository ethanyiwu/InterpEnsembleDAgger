def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup", "marinara", "bbq", "barbecue", "pasta sauce")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]

    def in_basket(o):
        cur = next((p for p in robot.objects() if p.description == o.description), None)
        if cur is None:
            return False
        b = next(p for p in robot.objects() if p.category == "basket")
        return (abs(cur.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(cur.pos[1] - b.pos[1]) < b.size[1] / 2)

    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
            if in_basket(o):
                break
