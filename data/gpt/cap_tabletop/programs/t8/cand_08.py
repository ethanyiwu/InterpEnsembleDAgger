def program(robot):
    blocks = []
    bowl = None
    for obj in robot.objects():
        words = set(obj.description.lower().replace("-", " ").split())
        if obj.category == "bowl" and "pink" in words:
            bowl = obj
        elif obj.category == "block" and words.intersection({"green", "forest"}):
            blocks.append(obj)

    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
