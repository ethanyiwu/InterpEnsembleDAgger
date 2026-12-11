def program(robot):
    objects = robot.objects()
    ramekins = [o for o in objects if o.category == "ramekin"]
    candidates = []
    for bowl in objects:
        if bowl.category == "bowl" and "black" in bowl.description.lower():
            for ramekin in ramekins:
                gaps = [max(0, abs(bowl.pos[i] - ramekin.pos[i]) -
                            (bowl.size[i] + ramekin.size[i]) / 2)
                        for i in (0, 1)]
                candidates.append((math.hypot(*gaps), bowl))
    bowl = min(candidates, key=lambda pair: pair[0])[1]
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
