def program(robot):
    warm = ("red", "orange", "yellow", "pink", "magenta", "gold", "amber", "coral", "crimson", "maroon")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "gray" in o.description.lower()
                or o.category == "bowl" and "grey" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(w in o.description.lower().split() for w in warm)]
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(bowl)
