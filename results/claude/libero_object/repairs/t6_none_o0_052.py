def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "pudding", "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    # Tall items go in first, flat items last, so nothing is set down on top
    # of a flat item and tipped out of the basket.
    items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
            except PrimitiveError:
                continue
            try:
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
