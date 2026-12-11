def program(robot):
    objects = robot.objects()
    white_mugs = [o for o in objects
                  if o.category == "mug" and "white" in o.description.lower().split()]
    mug = min(white_mugs, key=lambda o: len(o.description.split()))
    plates = sorted((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1], reverse=True)
    robot.grasp(mug)
    robot.place_on(plates[0])
