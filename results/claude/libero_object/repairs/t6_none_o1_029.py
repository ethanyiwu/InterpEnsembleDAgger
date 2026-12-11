def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]

    def refresh(o):
        for n in robot.objects():
            if n.description == o.description:
                return n
        return o

    def in_basket(o):
        b = refresh(basket)
        o = refresh(o)
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2
                and o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.03)

    # Put tall items in first so flat ones don't get buried or knock them over,
    # then nearer items first among similar heights.
    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: (-o.size[2],
                              math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
    for o in items:
        for _ in range(3):
            try:
                robot.grasp(refresh(o))
                robot.place_on(refresh(basket))
            except PrimitiveError:
                continue
            if in_basket(o):
                break
