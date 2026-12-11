def program(robot):
    objects = robot.objects()
    plates = [o for o in objects if o.category == "plate"]
    left = max(plates, key=lambda o: o.pos[1])
    right = min(plates, key=lambda o: o.pos[1])
    white = next(o for o in objects
                 if o.category == "mug" and o.description.lower() == "white mug")
    yellow = next(o for o in objects
                  if o.category == "mug" and "yellow" in o.description.lower()
                  and o is not white)
    for mug, plate in ((white, left), (yellow, right), (white, right)):
        robot.grasp(mug)
        robot.place_on(plate)
