def program(robot):
    objects = robot.objects()
    for obj in objects:
        if obj.category == "bowl" and "pink" in obj.description.lower():
            bowl = obj
            break
    for obj in objects:
        description = obj.description.lower()
        if obj.category == "block" and ("green" in description or "forest" in description):
            robot.grasp(obj)
            robot.place_on(bowl)
