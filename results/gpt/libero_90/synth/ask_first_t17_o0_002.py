def program(robot):
    bowls = sorted(
        (obj for obj in robot.objects()
         if obj.category == "bowl" and "black" in obj.description.lower()),
        key=lambda obj: obj.pos[0],
    )
    robot.grasp(bowls[len(bowls) // 2])
    robot.place_on(bowls[0])
