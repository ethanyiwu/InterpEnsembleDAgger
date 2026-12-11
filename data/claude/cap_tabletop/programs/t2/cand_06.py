def program(robot):
    cool = {"blue", "green", "cyan", "purple", "violet", "teal", "turquoise", "navy", "indigo", "aqua"}
    objs = robot.objects()
    bowl = [o for o in objs if o.category == "bowl" and "brown" in o.description.lower().split()][0]
    targets = [o for o in objs
               if o.description.lower().split()[-1] == "block"
               and cool & set(o.description.lower().split())]
    for o in targets:
        for attempt in range(3):
            try:
                robot.grasp(o)
                robot.place_on(bowl)
                break
            except PrimitiveError:
                pass
