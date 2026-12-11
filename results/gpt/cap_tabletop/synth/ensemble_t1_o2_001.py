def program(robot):
    objects = robot.objects()
    bowl = next(obj for obj in objects if obj.category == "bowl"
                and {"gray", "grey"}.intersection(obj.description.lower().split()))
    warm_colors = {"red", "orange", "yellow", "pink", "brown"}
    for obj in objects:
        if obj.category == "block" and warm_colors.intersection(obj.description.lower().split()):
            robot.grasp(obj)
            robot.place_on(bowl)
