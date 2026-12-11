def program(robot):
    def find(desc):
        return next(o for o in robot.objects() if o.description == desc)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup", "marinara", "bbq", "barbecue", "pasta sauce")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]
    for o in targets:
        for _ in range(3):
            try:
                cur = find(o.description)
                if in_basket(cur, basket):
                    break
                robot.grasp(cur)
                robot.place_on(basket)
                if in_basket(find(o.description), basket):
                    break
            except PrimitiveError:
                continue
