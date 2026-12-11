def program(robot):
    keys = ("tomato", "ketchup", "bbq", "barbecue", "marinara", "salsa", "pasta sauce")

    def basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    descs = [o.description for o in robot.objects()
             if o.category != "basket" and any(k in o.description.lower() for k in keys)]
    for d in descs:
        for _ in range(4):
            o, b = find(d), basket()
            if o is None or inside(o, b):
                break
            try:
                robot.grasp(o)
                robot.place_on(b)
            except PrimitiveError:
                continue
