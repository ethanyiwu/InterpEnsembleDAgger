def program(robot):
    objs = robot.objects()

    def score(o, words):
        text = (o.category + " " + o.description).lower().replace("_", " ").split()
        return sum(w in text for w in words)

    def best(words, exclude=()):
        cands = [o for o in objs if o not in exclude and o.category.lower() != "basket"]
        cands.sort(key=lambda o: -score(o, words))
        return cands[0] if cands and score(cands[0], words) > 0 else None

    baskets = [o for o in objs if "basket" in o.category.lower() or "basket" in o.description.lower()]
    if not baskets:
        return
    basket = max(baskets, key=lambda o: o.size[0] * o.size[1])

    cheese = best(["cream", "cheese"])
    butter = best(["butter"], exclude=[cheese] if cheese else ())
    items = [o for o in (cheese, butter) if o is not None]

    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    for item in items:
        for _ in range(3):
            try:
                robot.grasp(item)
            except Exception:
                continue
            robot.place_on(basket)
            break
