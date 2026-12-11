def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    names = [o.description for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]

    def cur(name):
        return next(o for o in robot.objects() if o.description == name)

    def in_basket(name):
        b = next(o for o in robot.objects() if o.category == "basket")
        o = cur(name)
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2)

    bx, by = basket.pos[0], basket.pos[1]
    dx, dy = basket.size[0] / 4, basket.size[1] / 4
    spots = [None, (bx - dx, by - dy), (bx + dx, by + dy),
             (bx - dx, by + dy), (bx + dx, by - dy)]

    for _ in range(3):
        todo = [n for n in names if not in_basket(n)]
        if not todo:
            break
        gx, gy, _ = robot.gripper_pos()
        todo.sort(key=lambda n: (-cur(n).size[2],
                                 math.hypot(cur(n).pos[0] - gx, cur(n).pos[1] - gy)))
        for n in todo:
            for spot in spots:
                try:
                    robot.grasp(cur(n))
                    if spot is None:
                        robot.place_on(basket)
                    else:
                        robot.place_at(*spot)
                except PrimitiveError:
                    continue
                if in_basket(n):
                    break
