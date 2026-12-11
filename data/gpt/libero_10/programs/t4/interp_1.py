def program(robot):
    objects = robot.objects()
    plates = [o for o in objects if o.category == "plate"]
    white = next(o for o in objects
                 if o.category == "mug" and o.description.strip().lower() == "white mug")
    yellow_white = next(o for o in objects
                        if o.category == "mug"
                        and "yellow" in o.description.lower()
                        and "white" in o.description.lower())
    robot.grasp(white)
    robot.place_on(min(plates, key=lambda o: o.pos[1]))
    robot.grasp(yellow_white)
    robot.place_on(max(plates, key=lambda o: o.pos[1]))
