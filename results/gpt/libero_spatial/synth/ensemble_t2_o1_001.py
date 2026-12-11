def program(robot):
    objects = robot.objects()
    bowl = min(
        (obj for obj in objects
         if obj.category == "bowl" and "black" in obj.description.lower()),
        key=lambda obj: (obj.pos[0] + 0.20) ** 2 + obj.pos[1] ** 2,
    )
    plate = next(obj for obj in objects if obj.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
