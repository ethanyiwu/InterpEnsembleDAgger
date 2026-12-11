def program(robot):
    keys = ("tomato", "ketchup", "marinara", "pasta sauce", "bbq", "barbecue")

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def basket_now():
        return next(o for o in robot.objects() if o.category == "basket")

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2
                and o.pos[2] < b.pos[2] + b.size[2] / 2 + o.size[2])

    objs = robot.objects()
    targets = [o.description for o in objs
               if o.category != "basket" and any(k in o.description.lower() for k in keys)]
    for desc in targets:
        for _ in range(4):
            o, b = find(desc), basket_now()
            if o is None or in_basket(o, b):
                break
            try:
                robot.grasp(o)
                robot.place_on(b)
            except Exception:
                continue
