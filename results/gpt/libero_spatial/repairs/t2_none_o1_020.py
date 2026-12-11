def program(robot):
    objects = robot.objects()
    xs, ys, _ = zip(*(obj.pos for obj in objects))
    cx = (min(xs) + max(xs)) / 2
    cy = (min(ys) + max(ys)) / 2
    bowls = [obj for obj in objects
             if obj.category == "bowl" and "black" in obj.description.lower()]

    def center_distance(obj):
        x, y, _ = obj.pos
        return ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5

    bowl = min(bowls, key=center_distance)
    cutoff = center_distance(bowl) + min(bowl.size[:2]) / 2
    gx, gy, _ = robot.gripper_pos()
    bowl = min(
        (obj for obj in bowls if center_distance(obj) <= cutoff),
        key=lambda obj: ((obj.pos[0] - gx) ** 2 + (obj.pos[1] - gy) ** 2,
                         center_distance(obj)),
    )
    plate = next(obj for obj in objects if obj.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
