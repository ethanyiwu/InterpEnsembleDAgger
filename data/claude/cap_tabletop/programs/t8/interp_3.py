def program(robot):
    forest = ["green", "olive", "brown", "khaki", "tan", "lime", "emerald", "moss", "forest", "jade", "sage", "teal", "umber", "beige"]
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description)
    for o in objs:
        if o.category == "block" and any(c in o.description.lower() for c in forest):
            try:
                robot.grasp(o)
                robot.place_on(bowl)
            except PrimitiveError:
                pass
