def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and o.description.lower() == "pink bowl"]
    blocks = [o for o in objects
              if o.category == "block" and "green" in o.description.lower().split()]
    assert len(bowls) == 1, "Expected exactly one pink bowl"
    assert blocks, "Expected green blocks matching forest-colored"
    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowls[0])
