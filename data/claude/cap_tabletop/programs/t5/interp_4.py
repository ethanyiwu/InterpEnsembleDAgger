def program(robot):
    objs = robot.objects()
    blocks = [o for o in objs if o.category == "block"]
    bowl = next(o for o in objs if o.category == "bowl" and "blue" in o.description)
    ranking = ["yellow", "gold", "orange", "amber", "lime", "beige", "tan", "brown", "red"]
    def score(o):
        d = o.description.lower()
        for i, c in enumerate(ranking):
            if c in d:
                return i
        return len(ranking)
    if not blocks:
        return
    target = min(blocks, key=score)
    robot.grasp(target)
    robot.place_on(bowl)
