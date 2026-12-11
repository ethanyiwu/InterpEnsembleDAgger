def program(robot):
    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    def find(desc):
        return next(o for o in robot.objects() if o.description == desc)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup", "marinara", "pasta sauce", "bbq", "barbecue")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]
    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(find(o.description))
                robot.place_on(find(basket.description))
            except PrimitiveError:
                continue
            if in_basket(find(o.description), find(basket.description)):
                break
