def program(robot):
    greens = {"green", "forest", "olive", "lime", "emerald", "moss", "jade", "sage", "teal"}
    objs = robot.objects()
    words = lambda o: set(o.description.lower().replace("-", " ").split())
    bowl = next(o for o in objs if {"pink", "bowl"} <= words(o) or
                (o.category == "bowl" and "pink" in words(o)))
    targets = [o for o in objs if o is not bowl and
               ("block" in words(o) or o.category == "block") and words(o) & greens]
    targets.sort(key=lambda o: math.dist(o.pos[:2], bowl.pos[:2]))
    for b in targets:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(bowl)
                break
            except Exception:
                continue
