def program(robot):
    objects = robot.objects()
    bowls = [obj for obj in objects
             if obj.category == "bowl" and "black" in obj.description.lower()]
    plate = next(obj for obj in objects if obj.category == "plate")

    def distance_to_origin(obj):
        x, y, _ = obj.pos
        return (x * x + y * y) ** 0.5

    closest = min(map(distance_to_origin, bowls))
    cx = sum(obj.pos[0] for obj in objects) / len(objects)
    cy = sum(obj.pos[1] for obj in objects) / len(objects)
    bowl = min(
        (obj for obj in bowls if distance_to_origin(obj) <= closest + 0.01),
        key=lambda obj: (obj.pos[0] - cx) ** 2 + (obj.pos[1] - cy) ** 2,
    )
    robot.grasp(bowl)
    robot.place_on(plate)
