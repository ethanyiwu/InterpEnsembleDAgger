def program(robot):
    dairy_words = ("milk", "butter", "cream cheese", "cheese", "yogurt", "yoghurt", "cream", "dairy")
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket" or "basket" in o.description.lower())
    dairy = [o for o in objs
             if o is not basket
             and any(w in (o.description + " " + o.category).lower() for w in dairy_words)
             and "dressing" not in o.description.lower()]
    gx, gy, _ = robot.gripper_pos()
    dairy.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    for o in dairy:
        for _ in range(3):
            try:
                robot.grasp(o)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(basket)
