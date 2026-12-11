def program(robot):
    objects = robot.objects()
    plates = [o for o in objects if o.category == "plate"]
    left = max(plates, key=lambda o: o.pos[1])
    right = min(plates, key=lambda o: o.pos[1])
    for description, plate in [("white mug", left),
                               ("yellow and white mug", right)]:
        mug = next(o for o in objects
                   if o.category == "mug" and o.description == description)
        robot.grasp(mug)
        robot.place_on(plate)
