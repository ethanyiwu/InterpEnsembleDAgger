def program(robot):
    objects = robot.objects()
    block = next(o for o in objects
                 if o.category == "block" and "red" in o.description.lower().split())
    closest = None
    best_distance = math.inf
    for obj in objects:
        if obj.category == "bowl":
            distance = math.hypot(obj.pos[0] - block.pos[0],
                                  obj.pos[1] - block.pos[1])
            if distance < best_distance:
                closest, best_distance = obj, distance
    robot.grasp(block)
    robot.place_on(closest)
