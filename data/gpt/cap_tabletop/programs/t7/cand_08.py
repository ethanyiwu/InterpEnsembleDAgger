def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and "yellow" in o.description.lower().split()]
    blocks = [o for o in objects
              if o.category == "block" and "blue" in o.description.lower().split()]
    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowls[0])
