def program(robot):
    objects = robot.objects()
    bowl = next((obj for obj in objects
                 if obj.category == "bowl"
                 and "pink" in obj.description.lower().split()), None)
    if bowl is None:
        return

    x, y, _ = bowl.pos
    for block in objects:
        if block.category != "block":
            continue
        words = block.description.lower().replace("-", " ").split()
        if "green" in words or "forest" in words:
            robot.grasp(block)
            robot.place_at(x, y)
