def program(robot):
    objects = robot.objects()
    cx = sum(obj.pos[0] for obj in objects) / len(objects)
    cy = sum(obj.pos[1] for obj in objects) / len(objects)

    bowl = min(
        (obj for obj in objects
         if obj.category == "bowl" and "black" in obj.description.lower()),
        key=lambda obj: (obj.pos[0] - cx) ** 2 + (obj.pos[1] - cy) ** 2,
    )
    plate = next(obj for obj in objects if obj.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
