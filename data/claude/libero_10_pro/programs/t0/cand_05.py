def program(robot):
    objs = robot.objects()

    baskets = [o for o in objs if o.category == "basket" or "basket" in o.description.lower()]
    basket = max(baskets, key=lambda o: o.size[0] * o.size[1] * o.size[2])

    def score(o, words):
        d = set(o.description.lower().replace("_", " ").split())
        return sum(w in d for w in words) + (0.5 if o.category == "can" else 0)

    wanted = [("alphabet", "soup"), ("tomato", "sauce")]
    used = set()
    for words in wanted:
        cands = [o for o in objs if o is not basket and id(o) not in used and score(o, words) >= 2]
        if not cands:
            continue
        target = max(cands, key=lambda o: score(o, words))
        used.add(id(target))
        for _ in range(3):
            try:
                robot.grasp(target)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
