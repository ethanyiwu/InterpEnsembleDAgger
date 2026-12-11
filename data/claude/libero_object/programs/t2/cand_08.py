def program(robot):
    dairy = {"milk", "butter", "cheese", "yogurt", "yoghurt", "cream", "kefir"}
    objs = robot.objects()
    basket = min((o for o in objs if o.category == "basket"),
                 key=lambda b: b.size[0] * b.size[1], default=None)
    if basket is None:
        return

    def tokens(o):
        return set((o.description + " " + o.category).lower().replace("_", " ").split())

    items = [o for o in objs if o is not basket and tokens(o) & dairy]
    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
