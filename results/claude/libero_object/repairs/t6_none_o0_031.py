def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    def refresh(o):
        for n in robot.objects():
            if n.description == o.description:
                return n
        return o

    def in_basket(o):
        b = refresh(basket)
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2 and
                o.pos[2] <= b.pos[2] + b.size[2] / 2 + 0.05)

    for o in items:
        for _ in range(4):
            o = refresh(o)
            if in_basket(o):
                break
            try:
                robot.grasp(o)
                robot.place_on(refresh(basket))
            except PrimitiveError:
                continue
