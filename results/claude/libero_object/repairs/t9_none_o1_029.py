def program(robot):
    def find(desc):
        return next(o for o in robot.objects() if o.description == desc)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2
                and o.pos[2] > b.pos[2] - b.size[2] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup", "marinara", "pasta sauce", "bbq", "barbecue")
    targets = [o.description for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]
    for d in targets:
        for _ in range(3):
            try:
                o = find(d)
                b = find(basket.description)
                if in_basket(o, b):
                    break
                robot.grasp(o)
                robot.place_on(b)
                if in_basket(find(d), find(basket.description)):
                    break
            except PrimitiveError:
                continue
