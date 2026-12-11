def program(robot):
    objects = robot.objects()
    ramekin = next(o for o in objects if o.category == "ramekin")
    plate = next(o for o in objects if o.category == "plate")

    for bowl in objects:
        if bowl.category != "bowl" or "black" not in bowl.description.lower():
            continue
        gaps = [
            max(0, abs(bowl.pos[i] - ramekin.pos[i])
                - (bowl.size[i] + ramekin.size[i]) / 2)
            for i in (0, 1)
        ]
        tolerance = 0.5 * max(*bowl.size[:2], *ramekin.size[:2])
        if math.hypot(*gaps) <= tolerance:
            robot.grasp(bowl)
            robot.place_on(plate)
            return
