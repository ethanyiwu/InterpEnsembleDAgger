def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant",
                "pudding", "chocolate", "honey", "syrup", "fruit", "banana"]
    exclude = ["sauce", "ketchup", "dressing", "soup", "mustard", "mayo"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)
             and not any(e in o.description.lower() for e in exclude)]
    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
