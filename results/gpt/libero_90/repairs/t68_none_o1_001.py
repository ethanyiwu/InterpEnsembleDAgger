def program(robot):
    objects = robot.objects()
    mug = next(o for o in objects
               if o.category == "mug" and o.description == "yellow and white mug")
    plates = [o for o in objects if o.category == "plate"]
    xs, ys = zip(*(o.pos[:2] for o in plates))
    if max(xs) - min(xs) > max(ys) - min(ys):
        plate = max(plates, key=lambda o: (o.pos[0], -o.pos[1]))
    else:
        plate = min(plates, key=lambda o: o.pos[1])
    robot.grasp(mug)
    robot.place_on(plate)
