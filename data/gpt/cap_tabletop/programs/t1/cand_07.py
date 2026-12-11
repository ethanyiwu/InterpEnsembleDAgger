def program(robot):
    groups = {}
    for obj in robot.objects():
        words = obj.description.lower().replace("grey", "gray").split()
        for word in words:
            groups.setdefault((obj.category, word), []).append(obj)

    bowl = groups[("bowl", "gray")][0]
    for color in ("red", "orange", "yellow", "pink"):
        for block in groups.get(("block", color), []):
            robot.grasp(block)
            robot.place_on(bowl)
