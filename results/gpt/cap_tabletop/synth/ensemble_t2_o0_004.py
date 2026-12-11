def program(robot):
    objects = robot.objects()
    bowl = next((obj for obj in objects if obj.category == "bowl"
                 and "brown" in obj.description.lower().split()), None)
    if bowl is None:
        return

    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [obj for obj in objects if obj.category == "block"
              and cool.intersection(obj.description.lower().replace("-", " ").split())]

    x, y, _ = bowl.pos
    blocks.sort(key=lambda obj: (obj.pos[0] - x)**2 + (obj.pos[1] - y)**2,
                reverse=True)
    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
