def program(robot):
    objects = robot.objects()
    mug = next(o for o in objects
               if o.category == "mug" and "red" in o.description.lower().split())
    plates = [o for o in objects if o.category == "plate"]
    xs, ys, _ = zip(*(p.pos for p in plates))
    axis = 0 if max(xs) - min(xs) > max(ys) - min(ys) else 1
    plate = min(plates, key=lambda p: p.pos[axis])
    robot.grasp(mug)
    robot.place_on(plate)
