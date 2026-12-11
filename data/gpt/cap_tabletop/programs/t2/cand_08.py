def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if "brown bowl" in o.description.lower())
    colors = ("blue", "green", "cyan", "purple", "violet", "indigo",
              "teal", "turquoise", "aqua", "lavender")
    blocks = [o for o in objects if o.category == "block"
              and any(c in o.description.lower() for c in colors)]
    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
