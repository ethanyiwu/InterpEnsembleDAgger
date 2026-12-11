def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def is_item(o):
        text = (o.description + " " + o.category.replace("_", " ")).lower()
        return o.category != "basket" and any(k in text for k in keywords)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2
                and o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.02)

    for _ in range(4):
        objs = robot.objects()
        basket = next(o for o in objs if o.category == "basket")
        todo = [o for o in objs if is_item(o) and not in_basket(o, basket)]
        if not todo:
            break
        gx, gy, _ = robot.gripper_pos()
        todo.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
        for o in todo:
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(basket)
                except PrimitiveError:
                    continue
                objs = robot.objects()
                basket = next(b for b in objs if b.category == "basket")
                cur = next((x for x in objs if x.description == o.description), o)
                if in_basket(cur, basket):
                    break
                o = cur
