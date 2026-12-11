def program(robot):
    objs = robot.objects()

    def words(o):
        return set(o.description.lower().replace("_", " ").split())

    containers = [o for o in objs if "basket" in o.category.lower() or "basket" in words(o)]
    if not containers:
        return
    basket = max(containers, key=lambda o: o.size[0] * o.size[1] * o.size[2])

    def best_match(keywords):
        cands = [o for o in objs if o is not basket]
        scored = [(len(keywords & words(o)), o.category == "can", o) for o in cands]
        scored = [s for s in scored if s[0] > 0]
        if not scored:
            return None
        return max(scored, key=lambda s: (s[0], s[1]))[2]

    picked = []
    for kw in ({"alphabet", "soup"}, {"tomato", "sauce"}):
        o = best_match(kw)
        if o is not None and o not in picked:
            picked.append(o)

    for o in picked:
        for _ in range(3):
            try:
                robot.grasp(o)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
