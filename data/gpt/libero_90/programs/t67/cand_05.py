def program(robot):
    objects = robot.objects()
    mugs = [o for o in objects if o.category == "mug"
            and set(o.description.lower().split()) == {"white", "mug"}]
    plates = sorted((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1])
    robot.grasp(mugs[0])
    robot.place_on(plates[-1])
