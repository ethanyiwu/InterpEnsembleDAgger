def program(robot):
    bowls = sorted(
        (obj for obj in robot.objects()
         if obj.category == "bowl" and obj.description.lower() == "black bowl"),
        key=lambda obj: obj.pos[0],
        reverse=True,
    )
    robot.grasp(bowls[0])
    robot.place_on(bowls[len(bowls) // 2])
