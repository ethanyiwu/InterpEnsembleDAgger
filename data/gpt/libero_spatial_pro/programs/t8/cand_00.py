def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    plates = [o for o in objects if o.category == "plate"]
    bowl, plate = min(
        ((b, p) for b in bowls for p in plates),
        key=lambda pair: sum((pair[0].pos[i] - pair[1].pos[i]) ** 2
                             for i in (0, 1))
    )
    robot.grasp(bowl)
    robot.place_on(plate)
