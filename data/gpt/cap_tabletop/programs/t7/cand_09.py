def program(robot):
    labeled = [(obj, set(obj.description.lower().split()))
               for obj in robot.objects()]
    bowl = next(obj for obj, words in labeled
                if {"yellow", "bowl"} <= words)
    for obj, words in labeled:
        if {"blue", "block"} <= words:
            robot.grasp(obj)
            robot.place_on(bowl)
