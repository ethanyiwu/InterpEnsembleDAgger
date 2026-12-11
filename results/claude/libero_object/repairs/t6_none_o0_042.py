def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(desc):
        o, b = find(desc), next(o for o in robot.objects() if o.category == "basket")
        return (o is not None
                and abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    objs = robot.objects()
    items = [o for o in objs if o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]
    # tall items first so short ones don't block them; then by distance
    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
    for it in items:
        for _ in range(4):
            if in_basket(it.description):
                break
            try:
                robot.grasp(find(it.description))
                robot.place_on(next(o for o in robot.objects() if o.category == "basket"))
            except PrimitiveError:
                continue
