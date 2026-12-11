def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and "blue" in o.description.lower().split()]
    blocks = [o for o in objects
              if o.category == "block" and "yellow" in o.description.lower().split()]
    assert len(bowls) == 1, "Expected exactly one blue bowl"
    assert blocks, "Expected at least one yellow block"
    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowls[0])
