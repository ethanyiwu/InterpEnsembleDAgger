def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = [obj for obj in objects if obj.category == "bowl"]
    right = min(bowls, key=lambda bowl: bowl.pos[1])
    left = max(bowls, key=lambda bowl: bowl.pos[1])
    right_pos = right.pos

    robot.grasp(left)
    robot.place_on(right)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    base = min(bowls, key=lambda bowl: math.dist(bowl.pos, right_pos))
    robot.grasp(base)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    base = min(bowls, key=lambda bowl: math.dist(bowl.pos[:2], tray.pos[:2]))
    others = [bowl for bowl in bowls if bowl is not base]
    if all(math.dist(bowl.pos[:2], base.pos[:2]) > base.size[1] / 4
           for bowl in others):
        top = min(others, key=lambda bowl: math.dist(bowl.pos[:2], right_pos[:2]))
        robot.grasp(top)
        robot.place_on(base)
