def program(robot):
    objects = robot.objects()
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda bowl: bowl.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")
    right_pos = right.pos

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    right = min(bowls, key=lambda bowl: math.dist(bowl.pos, right_pos))
    left = min((bowl for bowl in bowls if bowl is not right),
               key=lambda bowl: math.dist(bowl.pos[:2], tray.pos[:2]))

    robot.grasp(right)
    robot.place_on(left)
