def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and "blue" in o.description.lower()]
    blocks = [o for o in objects
              if o.category == "block" and "yellow" in o.description.lower()]
    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowls[0])
