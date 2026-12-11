def program(robot):
    objs = robot.objects()

    def norm(s):
        return s.lower().replace("_", " ")

    def find(term):
        matches = [o for o in objs
                   if term in norm(o.description) or term in norm(o.category)]
        return min(matches, key=lambda o: math.sqrt(sum(c * c for c in o.pos)))

    basket = find("basket")
    for term in ["cream cheese", "butter"]:
        target = find(term)
        for _ in range(3):
            try:
                robot.grasp(target)
                break
            except PrimitiveError:
                pass
        robot.place_on(basket)
