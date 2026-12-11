def program(robot):
    RED = ["red", "crimson", "scarlet", "maroon", "burgundy", "ruby", "cherry",
           "rose", "magenta", "pink", "salmon", "coral"]
    GREEN = ["green", "emerald", "lime", "olive", "jade", "forest", "mint",
             "teal", "sage", "chartreuse"]

    def score(obj, family):
        words = obj.description.lower().replace("-", " ").split()
        best = None
        for rank, color in enumerate(family):
            if any(color in w for w in words):
                best = rank if best is None else min(best, rank)
        return best

    def pick(category, family):
        cands = [(score(o, family), o) for o in robot.objects()
                 if category in o.category.lower()]
        cands = [(s, o) for s, o in cands if s is not None]
        if not cands:
            return None
        return min(cands, key=lambda t: t[0])[1]

    block = pick("block", RED)
    bowl = pick("bowl", GREEN)
    if block is None or bowl is None:
        return

    robot.grasp(block)
    robot.place_on(bowl)
