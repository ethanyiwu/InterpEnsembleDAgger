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
        cur = next((c for c in robot.objects() if c.description == desc), None)
        b = next((c for c in robot.objects() if c.category == "basket"), basket)
        if cur is None:
            return True
        return (abs(cur.pos[0] - b.pos[0]) <= b.size[0] / 2 + 0.02 and
                abs(cur.pos[1] - b.pos[1]) <= b.size[1] / 2 + 0.02)

    for o in items:
        for _ in range(3):
            try:
                cur = next((c for c in robot.objects()
                            if c.description == o.description), o)
                robot.grasp(cur)
                b = next((c for c in robot.objects()
                          if c.category == "basket"), basket)
                robot.place_on(b)
            except PrimitiveError:
                continue
            if in_basket(o.description):
                break
