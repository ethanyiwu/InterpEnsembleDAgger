def program(robot):
    keys = ("tomato", "ketchup", "marinara", "pasta sauce")

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2
                and o.pos[2] > b.pos[2] - b.size[2] / 2)

    b0 = basket()
    descs = [o.description for o in robot.objects()
             if o.category != "basket" and any(k in o.description.lower() for k in keys)]
    for d in descs:
        for attempt in range(4):
            o, b = find(d), basket()
            if o is None or in_basket(o, b):
                break
            try:
                robot.grasp(o)
                if attempt < 2:
                    robot.place_on(b)
                else:
                    robot.place_at(b.pos[0], b.pos[1])
            except PrimitiveError:
                continue
