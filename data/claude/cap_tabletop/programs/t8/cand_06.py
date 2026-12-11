def program(robot):
    objs = robot.objects()
    words = lambda o: set(o.description.lower().replace("-", " ").split())
    bowls = [o for o in objs if o.category == "bowl" and "pink" in words(o)]
    if not bowls:
        bowls = [o for o in objs if "pink" in o.description.lower()]
    target = bowls[0]
    green_words = {"green", "forest", "olive", "lime", "emerald", "moss", "jade", "sage", "teal"}
    blocks = [o for o in objs if o.category == "block" and words(o) & green_words]
    blocks.sort(key=lambda o: math.dist(o.pos[:2], target.pos[:2]))
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(target)
                break
            except Exception:
                continue
