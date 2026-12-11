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

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    for _ in range(4):
        basket, items = scene()
        todo = [o for o in items if not inside(o, basket)]
        if not todo:
            break
        # tall items first so flat items don't get knocked out / buried under them
        todo.sort(key=lambda o: -o.size[2])
        for o in todo:
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(basket)
                except PrimitiveError:
                    continue
                basket, items = scene()
                cur = next((i for i in items if i.description == o.description), None)
                if cur is None or inside(cur, basket):
                    break
                o = cur
