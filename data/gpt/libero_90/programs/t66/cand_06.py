def program(robot):
    objects = robot.objects()
    mugs = [o for o in objects if o.category == "mug"]
    mug = sorted(mugs, key=lambda o: "red" not in
                 o.description.lower().replace("-", " ").split())[0]
    plates = sorted((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1])
    robot.grasp(mug)
    robot.place_on(plates[0])
