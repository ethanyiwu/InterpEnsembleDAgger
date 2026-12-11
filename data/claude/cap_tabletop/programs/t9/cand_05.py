def program(robot):
    green_words = {"green", "forest", "olive", "lime", "emerald", "moss", "jade", "sage", "mint"}
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    target = None
    for o in bowls:
        if "pink" in o.description.lower().split():
            target = o
            break
    if target is None:
        target = next(o for o in bowls if "pink" in o.description.lower())

    def is_green(o):
        words = set(o.description.lower().replace("-", " ").split())
        return o.category == "block" and bool(words & green_words)

    blocks = [o for o in objs if is_green(o)]
    tx, ty = target.pos[0], target.pos[1]
    blocks.sort(key=lambda o: math.hypot(o.pos[0] - tx, o.pos[1] - ty))
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(target)
                break
            except Exception:
                continue
