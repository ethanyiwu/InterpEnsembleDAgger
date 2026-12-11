def program(robot):
    keys = ("tomato", "ketchup", "marinara", "pasta sauce", "bbq", "barbecue")

    def find(desc):
        return next(o for o in robot.objects() if o.description == desc)

    def in_basket(desc):
        b = next(o for o in robot.objects() if o.category == "basket")
        o = find(desc)
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    objs = robot.objects()
    targets = [o.description for o in objs
               if o.category != "basket" and any(k in o.description.lower() for k in keys)]
    for desc in targets:
        for _ in range(3):
            try:
                robot.grasp(find(desc))
                robot.place_on(next(o for o in robot.objects() if o.category == "basket"))
            except PrimitiveError:
                continue
            if in_basket(desc):
                break
