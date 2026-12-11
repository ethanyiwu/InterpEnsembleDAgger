def program(robot):
    dairy_tokens = {"milk", "butter", "cheese", "yogurt", "yoghurt", "cream", "dairy", "kefir"}
    dairy_categories = {"cream_cheese", "milk", "butter", "yogurt", "cheese"}
    non_dairy_tokens = {"peanut", "almond", "soy", "oat", "coconut", "cocoa"}

    objs = robot.objects()
    baskets = [o for o in objs if "basket" in o.category.lower()]
    if not baskets:
        return
    basket = baskets[0]

    def is_dairy(o):
        tokens = set(o.description.lower().replace("_", " ").split())
        if tokens & non_dairy_tokens:
            return False
        return o.category.lower() in dairy_categories or bool(tokens & dairy_tokens)

    def dist(o):
        g = robot.gripper_pos()
        return math.hypot(o.pos[0] - g[0], o.pos[1] - g[1])

    targets = [o for o in objs if o is not basket and is_dairy(o)]
    while targets:
        o = min(targets, key=dist)
        targets.remove(o)
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
