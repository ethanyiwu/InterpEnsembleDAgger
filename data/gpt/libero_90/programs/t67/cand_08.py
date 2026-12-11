def program(robot):
    objects = robot.objects()
    mug = min((o for o in objects
               if o.category == "mug" and "white" in o.description.lower().split()),
              key=lambda o: len(o.description.split()))
    plates = sorted((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1])
    robot.grasp(mug)
    robot.place_on(plates[-1])
