def program(robot):
    objects = robot.objects()
    center_x, center_y = -0.08, 0.14
    bowl = min(
        (obj for obj in objects
         if obj.category == "bowl" and "black" in obj.description.lower()),
        key=lambda obj: (obj.pos[0] - center_x) ** 2 + (obj.pos[1] - center_y) ** 2,
    )
    plate = next(obj for obj in objects if obj.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
