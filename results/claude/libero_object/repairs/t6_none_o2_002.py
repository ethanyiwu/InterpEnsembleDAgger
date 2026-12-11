def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def get(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def in_basket(o):
        b = basket()
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    b0 = basket()
    descs = [o.description for o in robot.objects() if o.description != b0.description
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    descs.sort(key=lambda d: math.hypot(get(d).pos[0] - gx, get(d).pos[1] - gy))

    for _ in range(3):
        for d in descs:
            for _ in range(3):
                o = get(d)
                if o is None or in_basket(o):
                    break
                try:
                    robot.grasp(o)
                    robot.place_on(basket())
                except PrimitiveError:
                    continue
        if all(get(d) is None or in_basket(get(d)) for d in descs):
            break
