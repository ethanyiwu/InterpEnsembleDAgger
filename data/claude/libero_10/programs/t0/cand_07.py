def program(robot):
    objs = robot.objects()

    def score(o, words):
        text = (o.description + " " + o.category).lower().replace("_", " ")
        return sum(w in text for w in words)

    def best(words, pool):
        ranked = sorted(pool, key=lambda o: score(o, words), reverse=True)
        return ranked[0] if ranked and score(ranked[0], words) > 0 else None

    containers = [o for o in objs if "basket" in o.category.lower()]
    if not containers:
        containers = sorted(objs, key=lambda o: o.size[0] * o.size[1] * o.size[2], reverse=True)[:1]
    basket = containers[0]

    pool = [o for o in objs if o is not basket]
    soup = best(["alphabet", "soup"], pool)
    pool = [o for o in pool if o is not soup]
    sauce = best(["tomato", "sauce"], pool)

    for item in (soup, sauce):
        if item is None:
            continue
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
