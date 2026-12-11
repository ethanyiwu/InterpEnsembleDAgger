def program(robot):
    objects = robot.objects()
    bowl = max(
        (obj for obj in objects if obj.category == "bowl" and "black" in obj.description),
        key=lambda obj: obj.pos[0],
    )
    plate = next(obj for obj in objects if obj.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
