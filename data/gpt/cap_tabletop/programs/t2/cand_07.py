def program(robot):
    objects = robot.objects()
    colors = ("blue", "green", "cyan", "purple", "violet", "indigo",
              "teal", "turquoise", "aqua", "lavender")

    def description(obj):
        return " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "

    bowl = next(o for o in objects
                if " brown " in description(o) and " bowl " in description(o))
    blocks = [o for o in objects if o.category == "block"
              and any(" " + c + " " in description(o) for c in colors)]
    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
