def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    colors = ("blue", "green", "cyan", "purple", "violet", "indigo",
              "teal", "turquoise", "aqua", "lavender")
    for obj in objects:
        name = " " + obj.description.lower().replace("-", " ") + " "
        if obj.category == "block" and any(
                " " + color + " block " in name for color in colors):
            robot.grasp(obj)
            robot.place_on(bowl)
