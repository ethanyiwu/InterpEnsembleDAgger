def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant",
                "pudding"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    def in_basket(desc):
        b = next(o for o in robot.objects() if o.category == "basket")
        o = next((o for o in robot.objects() if o.description == desc), None)
        return o is not None and all(
            abs(o.pos[i] - b.pos[i]) <= b.size[i] / 2 for i in range(2))

    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
            if in_basket(o.description):
                break
            o = next((p for p in robot.objects()
                      if p.description == o.description), o)
