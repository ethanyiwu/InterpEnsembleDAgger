def program(robot):
    forest = ("green", "brown", "forest", "olive", "emerald", "moss", "jade", "khaki", "tan")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(g in o.description.lower() for g in forest)]
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(bowl)
                break
            except Exception:
                pass
