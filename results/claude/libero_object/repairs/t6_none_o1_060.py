def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def scene():
        objs = robot.objects()
        basket = next(o for o in objs if o.category == "basket")
        items = [o for o in objs if o is not basket
                 and any(k in o.description.lower() for k in keywords)]
        return basket, items

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2
                and o.pos[2] < b.pos[2] + b.size[2])

    for _ in range(4):
        basket, items = scene()
        todo = [o for o in items if not in_basket(o, basket)]
        if not todo:
            return
        # place tall items first so short ones don't get buried/knocked out
        gx, gy, _ = robot.gripper_pos()
        todo.sort(key=lambda o: (-o.size[2],
                                 math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
        for o in todo:
            desc = o.description
            for _ in range(3):
                try:
                    basket, items = scene()
                    cur = next((i for i in items if i.description == desc), None)
                    if cur is None or in_basket(cur, basket):
                        break
                    robot.grasp(cur)
                    robot.place_on(basket)
                except PrimitiveError:
                    continue
                basket, items = scene()
                cur = next((i for i in items if i.description == desc), None)
                if cur is not None and in_basket(cur, basket):
                    break
