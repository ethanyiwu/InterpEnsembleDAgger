def program(robot):
    dairy_tokens = {"milk", "butter", "cheese", "yogurt", "yoghurt", "cream", "dairy", "kefir"}
    objs = robot.objects()
    baskets = [o for o in objs if "basket" in o.category.lower()]
    if not baskets:
        return
    basket = baskets[0]

    def tokens(o):
        s = (o.category + " " + o.description).lower()
        for ch in "_-,./":
            s = s.replace(ch, " ")
        return set(s.split())

    targets = [o for o in objs if o is not basket and tokens(o) & dairy_tokens]

    def dist(o):
        g = robot.gripper_pos()
        return math.hypot(o.pos[0] - g[0], o.pos[1] - g[1])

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
