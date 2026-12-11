def program(robot):
    objects = robot.objects()
    bowls = [obj for obj in objects if obj.category == "bowl"]
    left = max(bowls, key=lambda bowl: bowl.pos[1])
    right = min(bowls, key=lambda bowl: bowl.pos[1])
    tray = next(obj for obj in objects if obj.category == "tray")

    robot.grasp(right)
    robot.place_on(tray)
    robot.grasp(left)
    robot.place_on(right)
