def program(robot):
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "blue" in o.description)
    sun_words = ("yellow", "gold")
    blocks = [o for o in objs if o.category == "block"
              and any(w in o.description for w in sun_words)]
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(bowl)
                break
            except PrimitiveError:
                continue
