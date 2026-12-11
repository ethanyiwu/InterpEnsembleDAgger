def program(robot):
    objects = robot.objects()
    xs, ys, _ = zip(*(obj.pos for obj in objects))
    cx = (min(xs) + max(xs)) / 2
    cy = (min(ys) + max(ys)) / 2
    bowl = min(
        (obj for obj in objects
         if obj.category == "bowl" and "black" in obj.description.lower()),
        key=lambda obj: (obj.pos[0] - cx) ** 2 + (obj.pos[1] - cy) ** 2,
    )
    plate = next(obj for obj in objects if obj.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
