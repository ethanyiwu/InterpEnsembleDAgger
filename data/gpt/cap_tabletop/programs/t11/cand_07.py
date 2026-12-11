def program(robot):
    objects = robot.objects()
    block = next(o for o in objects
                 if o.category == "block" and "red" in o.description.split())
    closest = None
    distance = math.inf
    for obj in objects:
        if obj.category == "bowl":
            d = math.hypot(obj.pos[0] - block.pos[0],
                           obj.pos[1] - block.pos[1])
            if d < distance:
                closest, distance = obj, d
    robot.grasp(block)
    robot.place_on(closest)
