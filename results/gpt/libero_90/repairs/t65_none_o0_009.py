def program(robot):
    objects = robot.objects()
    mug = next(o for o in objects
               if o.category == "mug" and "red" in o.description.lower().split())
    plates = [o for o in objects if o.category == "plate"]
    leftmost = max(plates, key=lambda o: (o.pos[1], -o.pos[0]))
    plate = min((o for o in plates
                 if leftmost.pos[1] - o.pos[1] <= leftmost.size[1] / 2),
                key=lambda o: (o.pos[0], -o.pos[1]))

    bottom = mug.pos[2] - mug.size[2] / 2
    if (all(abs(mug.pos[i] - plate.pos[i]) <= plate.size[i] / 4 for i in (0, 1))
            and -plate.size[2] / 4 < bottom - plate.pos[2]
            <= plate.size[2] / 2 + 0.02):
        return

    robot.grasp(mug)
    robot.place_on(plate)
