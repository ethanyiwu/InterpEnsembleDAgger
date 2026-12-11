def program(robot):
    objs = robot.objects()
    baskets = [o for o in objs if o.category == "basket" or "basket" in o.description.lower()]
    if not baskets:
        return
    basket = baskets[0]

    def score(o, words):
        d = o.description.lower().replace("_", " ")
        return sum(w in d for w in words)

    wanted = [("alphabet", "soup"), ("tomato", "sauce")]
    used = set()
    for words in wanted:
        cands = [o for o in objs if o is not basket and id(o) not in used and score(o, words) > 0]
        if not cands:
            continue
        cands.sort(key=lambda o: (-score(o, words), o.category != "can"))
        t = cands[0]
        used.add(id(t))
        for _ in range(3):
            try:
                robot.grasp(t)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
