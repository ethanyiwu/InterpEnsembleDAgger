def program(robot):
    palette = ("blue", "green", "cyan", "purple", "violet", "indigo",
               "teal", "turquoise", "aqua", "lavender")
    indexed = {}
    for obj in robot.objects():
        label = " " + obj.description.lower().replace("-", " ") + " "
        for color in ("brown",) + palette:
            if " " + color + " " in label:
                indexed.setdefault((obj.category, color), []).append(obj)

    bowl = indexed[("bowl", "brown")][0]
    moved = []
    for color in palette:
        for block in indexed.get(("block", color), []):
            if not any(block is previous for previous in moved):
                robot.grasp(block)
                robot.place_on(bowl)
                moved.append(block)
