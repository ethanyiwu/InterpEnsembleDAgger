def program(robot):
    objects = robot.objects()
    bowls = {o.description.lower().strip(): o
             for o in objects if o.category == "bowl"}
    target = bowls["yellow bowl"]
    blocks = [o for o in objects
              if o.category == "block" and "blue" in o.description.lower().split()]
    for block in blocks:
        robot.grasp(block)
        robot.place_on(target)
