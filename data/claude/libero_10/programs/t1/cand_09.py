def program(robot):
    objs = robot.objects()

    def score(o, words):
        text = (o.description + " " + o.category).lower().replace("_", " ")
        return sum(w in text for w in words)

    def best(words, exclude=()):
        cands = [o for o in objs if o not in exclude]
        top = max(cands, key=lambda o: score(o, words), default=None)
        return top if top is not None and score(top, words) > 0 else None

    basket = next((o for o in objs if o.category == "basket"), None) or best(["basket"])
    if basket is None:
        return

    cheese = best(["cream", "cheese"], exclude=[basket])
    butter = best(["butter"], exclude=[basket, cheese])

    for t in sorted([o for o in (cheese, butter) if o is not None],
                    key=lambda o: math.dist(o.pos[:2], basket.pos[:2])):
        for _ in range(3):
            try:
                robot.grasp(t)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
