def program(robot):
    objs = robot.objects()
    colors = {"red", "black", "yellow", "blue", "green", "brown", "pink", "orange", "gray", "grey", "purple"}

    def score(o):
        words = o.description.lower().replace("-", " ").split()
        s = 0
        if "white" in words:
            s += 10
        s -= sum(1 for w in words if w in colors)
        s -= 0.1 * len(words)
        return s

    mug = max((o for o in objs if o.category == "mug"), key=score)
    plates = sorted((o for o in objs if o.category == "plate"), key=lambda o: -o.pos[1])
    target = plates[0]

    for attempt in range(3):
        try:
            robot.grasp(mug)
            break
        except Exception:
            if attempt == 2:
                raise
    robot.place_on(target)
