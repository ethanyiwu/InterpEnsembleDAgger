def program(robot):
    objects = robot.objects()
    bowl = [o for o in objects if o.category == "bowl"
            and "pink" in o.description.lower().split()][0]
    blocks = [o for o in objects if o.category == "block"
              and {"green", "forest"} & set(
                  o.description.lower().replace("-", " ").split())]
    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
