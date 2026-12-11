def program(robot):
    objects = robot.objects()
    for obj in objects:
        if obj.category == "block" and "red" in obj.description.lower().split():
            block = obj
            break
    bowls = [obj for obj in objects if obj.category == "bowl"]
    target = min(bowls, key=lambda b: math.hypot(
        b.pos[0] - block.pos[0], b.pos[1] - block.pos[1]))
    robot.grasp(block)
    robot.place_on(target)
