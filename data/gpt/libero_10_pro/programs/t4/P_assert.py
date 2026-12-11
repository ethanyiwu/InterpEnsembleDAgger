def program(robot):
    objects = robot.objects()
    plates = [o for o in objects if o.category == "plate"]
    white = [o for o in objects
             if o.category == "mug" and o.description == "white mug"]
    yellow_white = [o for o in objects
                    if o.category == "mug" and o.description == "yellow and white mug"]

    assert len(plates) == 2
    assert len(white) == 1 and len(yellow_white) == 1
    left, right = sorted(plates, key=lambda o: o.pos[1], reverse=True)
    assert left.pos[1] > right.pos[1]

    robot.grasp(white[0])
    robot.place_on(left)
    robot.grasp(yellow_white[0])
    robot.place_on(right)
