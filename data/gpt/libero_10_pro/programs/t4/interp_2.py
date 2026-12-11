def program(robot):
    objects = robot.objects()
    plates = [o for o in objects if o.category == "plate"]
    left = max(plates, key=lambda o: o.pos[1] + o.size[1] / 2)
    right = min(plates, key=lambda o: o.pos[1] - o.size[1] / 2)
    white = next(o for o in objects
                 if o.category == "mug" and o.description.lower() == "white mug")
    yellow_white = next(o for o in objects
                        if o.category == "mug"
                        and "yellow" in o.description.lower()
                        and "white" in o.description.lower())
    robot.grasp(white)
    robot.place_on(left)
    robot.grasp(yellow_white)
    robot.place_on(right)
