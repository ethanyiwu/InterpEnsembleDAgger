def program(robot):
    warm = ("red", "orange", "yellow", "pink", "brown", "gold", "maroon", "crimson", "amber", "peach", "coral", "magenta")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "gray" in o.description or o.category == "bowl" and "grey" in o.description)
    blocks = [o for o in objs if o.category == "block" and any(w in o.description.lower().split() for w in warm)]
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                break
            except Exception:
                pass
        else:
            continue
        robot.place_on(bowl)
