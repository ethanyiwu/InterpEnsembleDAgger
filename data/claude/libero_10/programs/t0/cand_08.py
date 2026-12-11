def program(robot):
    objs = robot.objects()

    def score(o, words):
        text = (o.description + " " + o.category).lower()
        return sum(w in text for w in words)

    def best(words):
        cands = [o for o in objs if o.category != "basket"]
        top = max(cands, key=lambda o: score(o, words), default=None)
        return top if top is not None and score(top, words) > 0 else None

    baskets = [o for o in objs if "basket" in (o.category + o.description).lower()]
    if not baskets:
        return
    basket = baskets[0]

    gx, gy, _ = robot.gripper_pos()
    items = [best(["alphabet", "soup"]), best(["tomato", "sauce"])]
    items = [o for o in items if o is not None]
    items.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    for item in items:
        held = False
        for _ in range(3):
            try:
                robot.grasp(item)
                held = True
                break
            except PrimitiveError:
                pass
        if held:
            robot.place_on(basket)
