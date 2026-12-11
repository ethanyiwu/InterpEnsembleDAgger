def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    names = [o.description for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]

    def find(desc):
        return next(o for o in robot.objects() if o.description == desc)

    def in_basket(o):
        b = find(basket.description)
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2)

    gx, gy, _ = robot.gripper_pos()
    names.sort(key=lambda d: math.hypot(find(d).pos[0] - gx, find(d).pos[1] - gy))
    for d in names:
        for _ in range(5):
            o = find(d)
            if in_basket(o):
                break
            try:
                robot.grasp(o)
                robot.place_on(find(basket.description))
            except PrimitiveError:
                continue
    for _ in range(2):
        for d in names:
            o = find(d)
            if not in_basket(o):
                try:
                    robot.grasp(o)
                    robot.place_on(find(basket.description))
                except PrimitiveError:
                    pass
