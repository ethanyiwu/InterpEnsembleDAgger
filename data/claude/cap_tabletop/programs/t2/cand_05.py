def program(robot):
    cool = {"blue", "green", "cyan", "purple", "violet", "teal", "turquoise", "navy", "indigo", "aqua"}
    objs = robot.objects()
    words = lambda o: set(o.description.lower().split())
    target = [o for o in objs if o.category == "bowl" and "brown" in words(o)][0]
    blocks = [o for o in objs if o.category == "block" and words(o) & cool]
    for b in blocks:
        for attempt in range(3):
            try:
                robot.grasp(b)
                robot.place_on(target)
                break
            except PrimitiveError:
                pass
