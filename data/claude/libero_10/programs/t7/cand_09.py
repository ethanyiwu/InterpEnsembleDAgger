def program(robot):
    objs = robot.objects()

    def score(o, words, cat):
        d = o.description.lower()
        s = sum(w in d for w in words)
        if o.category == cat:
            s += 2
        return s

    def best(words, cat):
        cands = [o for o in objs if score(o, words, cat) > 0]
        return max(cands, key=lambda o: score(o, words, cat)) if cands else None

    basket = best(["basket"], "basket")
    soup = best(["alphabet", "soup"], "alphabet_soup")
    cheese = best(["cream", "cheese"], "cream_cheese")

    for item in (soup, cheese):
        if item is None or basket is None:
            continue
        for _ in range(3):
            try:
                robot.grasp(item)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
