def program(robot):
    objects = robot.objects()
    block, = [o for o in objects
              if o.category == "block" and "red" in o.description.split()]
    bowl, = [o for o in objects
             if o.category == "bowl" and "green" in o.description.split()]
    robot.grasp(block)
    robot.place_on(bowl)
