def program(robot):
    objects = robot.objects()
    bowl = next((obj for obj in objects
                 if obj.category == "bowl"
                 and "pink" in obj.description.lower().split()), None)
    if bowl is None:
        return

    for obj in objects:
        if (obj.category == "block"
                and "forest" in obj.description.lower().replace("-", " ").split()):
            robot.grasp(obj)
            robot.place_on(bowl)
