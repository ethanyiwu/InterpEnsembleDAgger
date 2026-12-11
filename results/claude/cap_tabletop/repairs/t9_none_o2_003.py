def program(robot):
    forest = ("green", "forest", "olive", "lime", "emerald", "moss", "jade", "brown")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(c in o.description.lower() for c in forest)]
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(bowl)
                break
            except Exception:
                pass
