def program(robot):
    objects = robot.objects()
    bowl = next(obj for obj in objects
                if "blue bowl" in obj.description.lower())
    for block in objects:
        if block.category == "block" and "yellow block" in block.description.lower():
            robot.grasp(block)
            robot.place_on(bowl)
