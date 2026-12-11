def program(robot):
    objects = robot.objects()
    bowl, best = None, float("inf")
    for r in objects:
        if r.category == "ramekin":
            for b in objects:
                if b.category == "bowl" and "black" in b.description.lower():
                    distance = math.hypot(b.pos[0] - r.pos[0],
                                          b.pos[1] - r.pos[1])
                    if distance < best:
                        bowl, best = b, distance
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
