def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl"
                and "gray" in o.description.lower().replace("grey", "gray"))
    warm = ("red", "orange", "yellow", "pink")
    blocks = [o for o in objects if o.category == "block"
              and any(word in warm for word in o.description.lower().split())]
    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
