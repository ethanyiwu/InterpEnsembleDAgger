def program(robot):
    objects = robot.objects()
    bowl, plate = min(
        ((b, p) for b in objects
         if b.category == "bowl" and "black" in b.description.lower()
         for p in objects if p.category == "plate"),
        key=lambda pair: (pair[0].pos[0] - pair[1].pos[0]) ** 2
                       + (pair[0].pos[1] - pair[1].pos[1]) ** 2
    )
    robot.grasp(bowl)
    robot.place_on(plate)
