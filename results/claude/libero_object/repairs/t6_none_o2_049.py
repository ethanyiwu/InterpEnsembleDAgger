def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant",
                "pudding"]

    def find_basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def in_basket(desc):
        b = find_basket()
        o = next((x for x in robot.objects() if x.description == desc), None)
        if o is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 + 0.01 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2 + 0.01)

    objs = robot.objects()
    basket = find_basket()
    items = [o for o in objs if o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    for o in items:
        desc = o.description
        for _ in range(3):
            cur = next((x for x in robot.objects() if x.description == desc), o)
            try:
                robot.grasp(cur)
                robot.place_on(find_basket())
            except PrimitiveError:
                continue
            if in_basket(desc):
                break
