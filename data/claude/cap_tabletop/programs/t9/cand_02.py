def program(robot):
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    words = ("green", "forest", "emerald", "olive", "lime")
    blocks = [o for o in objs if o.category == "block"
              and any(w in o.description.lower() for w in words)]
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(bowl)
                break
            except PrimitiveError:
                continue
