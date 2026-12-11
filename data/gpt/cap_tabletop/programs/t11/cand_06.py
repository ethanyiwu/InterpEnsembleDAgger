def program(robot):
    objects = robot.objects()
    block = next(o for o in objects
                 if o.category == "block" and "red" in o.description.lower().split())
    bowls = [o for o in objects if o.category == "bowl"]
    target = min(bowls, key=lambda b: math.hypot(
        b.pos[0] - block.pos[0], b.pos[1] - block.pos[1]))
    robot.grasp(block)
    robot.place_on(target)
