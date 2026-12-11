def program(robot):
    objects = robot.objects()
    block = next(o for o in objects
                 if "red" in o.description.lower()
                 and any(s in o.description.lower()
                         for s in ("block", "cube", "cuboid", "brick", "rectangular prism")))
    bowl = next(o for o in objects
                if "green" in o.description.lower()
                and "bowl" in o.description.lower())
    robot.grasp(block)
    robot.place_on(bowl)
