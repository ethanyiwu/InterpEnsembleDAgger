def program(robot):
    objects = robot.objects()
    bowl = next(obj for obj in objects
                if obj.category == "bowl" and obj.description.lower() == "brown bowl")
    for obj in objects:
        if obj.category == "block" and obj.description.lower() in {
            "blue block", "cyan block", "green block"
        }:
            robot.grasp(obj)
            robot.place_on(bowl)
