def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def in_basket(o):
        b = basket()
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    objs = robot.objects()
    descs = [o.description for o in objs if o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]

    for _ in range(4):
        pending = [find(d) for d in descs]
        pending = [o for o in pending if o is not None and not in_basket(o)]
        if not pending:
            break
        gx, gy, _ = robot.gripper_pos()
        pending.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
        for o in pending:
            for _ in range(3):
                cur = find(o.description)
                if cur is None or in_basket(cur):
                    break
                try:
                    robot.grasp(cur)
                    robot.place_on(basket())
                except PrimitiveError:
                    continue
                cur = find(o.description)
                if cur is not None and in_basket(cur):
                    break
