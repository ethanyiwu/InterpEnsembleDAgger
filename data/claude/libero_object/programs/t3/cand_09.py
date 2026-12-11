def program(robot):
    dairy_cats = {"carton", "milk", "cream_cheese", "butter", "yogurt", "cheese"}
    dairy_tokens = {"milk", "butter", "cheese", "yogurt", "yoghurt", "cream", "dairy"}

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")

    def dairy(o):
        tokens = set(o.description.lower().replace("_", " ").split())
        return o.category.lower() in dairy_cats or bool(tokens & dairy_tokens)

    gx, gy, _ = robot.gripper_pos()
    targets = sorted(
        (o for o in objs if o is not basket and dairy(o)),
        key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy),
    )

    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
