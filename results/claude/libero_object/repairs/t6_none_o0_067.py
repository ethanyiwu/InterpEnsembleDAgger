def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    names = [o.description for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o):
        b = find(basket.description) or basket
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    gx, gy, _ = robot.gripper_pos()
    def key(desc):
        o = find(desc)
        return (-max(o.size), math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    for _ in range(3):
        todo = [d for d in names if find(d) is not None and not in_basket(find(d))]
        if not todo:
            break
        todo.sort(key=key)
        for d in todo:
            for _ in range(3):
                o = find(d)
                if o is None or in_basket(o):
                    break
                try:
                    robot.grasp(o)
                    robot.place_on(find(basket.description) or basket)
                except PrimitiveError:
                    continue
