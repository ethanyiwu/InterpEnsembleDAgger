def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def get(desc):
        return next(o for o in robot.objects() if o.description == desc)

    def basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def in_basket(o):
        b = basket()
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2)

    objs = robot.objects()
    items = [o for o in objs if o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    # tall items first so they stand upright in the empty basket; then nearest
    items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
    descs = [o.description for o in items]

    for _ in range(3):
        for d in descs:
            for _ in range(3):
                o = get(d)
                if in_basket(o):
                    break
                try:
                    robot.grasp(o)
                    robot.place_on(basket())
                except PrimitiveError:
                    continue
        if all(in_basket(get(d)) for d in descs):
            break
