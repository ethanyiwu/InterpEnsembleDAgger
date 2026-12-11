def program(robot):
    objs = robot.objects()

    def find(*words, cat=None):
        best, best_score = None, -1
        for o in objs:
            d = o.description.lower()
            score = sum(w in d for w in words) + (2 if cat and o.category == cat else 0)
            if score > best_score:
                best, best_score = o, score
        return best

    plate = find("plate", cat="plate")
    mug = find("white", "mug", cat="mug")
    pudding = find("chocolate", "pudding", "box")

    def grab(o, tries=4):
        for i in range(tries):
            try:
                robot.grasp(o)
                return
            except PrimitiveError:
                if i == tries - 1:
                    raise

    grab(mug)
    robot.place_on(plate)

    grab(pudding)
    px, py = plate.pos[0], plate.pos[1]
    gap = plate.size[1] / 2 + math.hypot(pudding.size[0], pudding.size[1]) / 2 + 0.04
    robot.place_at(px, py - gap)
