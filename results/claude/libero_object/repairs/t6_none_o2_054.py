def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def scan():
        objs = robot.objects()
        basket = next(o for o in objs if o.category == "basket")
        items = [o for o in objs if o is not basket
                 and any(k in o.description.lower() for k in keywords)]
        return basket, items

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2)

    for _ in range(3):
        basket, items = scan()
        todo = [o for o in items if not inside(o, basket)]
        if not todo:
            break
        gx, gy, _ = robot.gripper_pos()
        # tall items first so flat items go on top instead of being covered/knocked out
        todo.sort(key=lambda o: (-round(o.size[2], 2),
                                 math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
        for o in todo:
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(basket)
                    break
                except PrimitiveError:
                    continue
