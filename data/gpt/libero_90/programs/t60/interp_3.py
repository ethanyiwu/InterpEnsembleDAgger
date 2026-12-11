def program(robot):
    objects = robot.objects()
    dark_colors = ("black", "charcoal", "ebony", "onyx", "obsidian",
                   "graphite", "dark gray", "dark grey")
    bowls = [
        o for o in objects
        if (o.category.lower() == "bowl" or "bowl" in o.description.lower())
        and any(color in o.description.lower() for color in dark_colors)
    ]
    bowl = max(bowls, key=lambda o: o.pos[1])
    tray = next(o for o in objects
                if o.category.lower() == "tray" or "tray" in o.description.lower())
    robot.grasp(bowl)
    robot.place_on(tray)
