def program(robot):
    objs = robot.objects()

    def score(o, words):
        text = (o.description + " " + o.category).lower().replace("_", " ")
        return sum(w in text for w in words)

    def best(words):
        cands = [o for o in objs if score(o, words) > 0]
        return max(cands, key=lambda o: score(o, words)) if cands else None

    baskets = [o for o in objs if o.category.lower() == "basket"] or [best(["basket"])]
    basket = baskets[0]
    if basket is None:
        return

    cream = best(["cream", "cheese"])
    butter = next((o for o in objs if "butter" in o.description.lower() and o is not cream), None)

    for t in [cream, butter]:
        if t is None:
            continue
        for _ in range(3):
            try:
                robot.grasp(t)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
