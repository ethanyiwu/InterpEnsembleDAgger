def program(robot):
    objects = robot.objects()
    plates = [o for o in objects if o.category == "plate"]
    left = max(plates, key=lambda o: o.pos[1])
    right = min(plates, key=lambda o: o.pos[1])
    mugs = {o.description.strip().lower(): o for o in objects if o.category == "mug"}
    for name, plate in (("white mug", left), ("yellow and white mug", right)):
        robot.grasp(mugs[name])
        robot.place_on(plate)
