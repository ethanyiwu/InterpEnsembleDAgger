def program(robot):
    objects = robot.objects()
    words = lambda obj: set(obj.description.lower().split())
    bowl = next(obj for obj in objects if {"yellow", "bowl"} <= words(obj))
    blocks = [obj for obj in objects if {"blue", "block"} <= words(obj)]
    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
