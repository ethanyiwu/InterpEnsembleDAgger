def program(robot):
    objects = robot.objects()
    for bowl in objects:
        if bowl.category == "bowl" and "yellow" in bowl.description:
            for block in objects:
                if block.category == "block" and "blue" in block.description:
                    robot.grasp(block)
                    robot.place_on(bowl)
            return
