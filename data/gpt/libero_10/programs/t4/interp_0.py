def program(robot):
    objects = robot.objects()
    plates = [o for o in objects if o.category == "plate"]
    white = next(o for o in objects if o.category == "mug" and o.description.strip().lower() == "white mug")
    bicolored = next(o for o in objects if o.category == "mug" and o.description.strip().lower() == "yellow and white mug")
    left = max(plates, key=lambda o: o.pos[1])
    right = min(plates, key=lambda o: o.pos[1])
    robot.grasp(white)
    robot.place_on(left)
    robot.grasp(bicolored)
    robot.place_on(right)
