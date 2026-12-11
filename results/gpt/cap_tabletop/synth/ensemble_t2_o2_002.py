def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower().split())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]
    x, y, _ = bowl.pos
    blocks.sort(key=lambda o: (o.pos[0] - x)**2 + (o.pos[1] - y)**2, reverse=True)
    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
