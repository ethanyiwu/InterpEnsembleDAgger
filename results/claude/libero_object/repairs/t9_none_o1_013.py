def program(robot):
    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o, basket):
        return (abs(o.pos[0] - basket.pos[0]) <= basket.size[0] / 2
                and abs(o.pos[1] - basket.pos[1]) <= basket.size[1] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup", "marinara", "pasta sauce", "bbq", "barbecue")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]
    for o in targets:
        for _ in range(3):
            cur = find(o.description) or o
            if in_basket(cur, basket):
                break
            try:
                robot.grasp(cur)
                robot.place_on(basket)
            except PrimitiveError:
                continue
            cur = find(o.description)
            if cur is None or in_basket(cur, basket):
                break
