def program(robot):
    greens = ["green", "teal", "olive", "lime", "forest", "emerald", "mint",
              "chartreuse", "jade", "sage", "moss", "seafoam", "khaki"]
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    for o in objs:
        d = o.description.lower()
        if o.category == "block" and any(g in d for g in greens):
            try:
                robot.grasp(o)
                robot.place_on(bowl)
            except PrimitiveError:
                pass
