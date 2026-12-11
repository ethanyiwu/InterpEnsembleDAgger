def program(robot):
    objects = robot.objects()
    bowl = next((obj for obj in objects
                 if obj.category == "bowl"
                 and "brown" in obj.description.lower().split()), None)
    if bowl is None:
        return

    cool = {"blue", "cyan", "green", "teal", "turquoise"}
    for obj in objects:
        if obj.category == "block" and cool.intersection(obj.description.lower().split()):
            robot.grasp(obj)
            robot.place_on(bowl)
