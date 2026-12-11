def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if "blue bowl" in o.description.lower())
    blocks = [o for o in objects
              if "yellow block" in o.description.lower()]
    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
