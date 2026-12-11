def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant",
                "pudding"]

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    names = [o.description for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    for name in names:
        for _ in range(3):
            cur = robot.objects()
            b = next(o for o in cur if o.category == "basket")
            o = next((x for x in cur if x.description == name), None)
            if o is None or in_basket(o, b):
                break
            try:
                robot.grasp(o)
                robot.place_on(b)
            except PrimitiveError:
                continue
