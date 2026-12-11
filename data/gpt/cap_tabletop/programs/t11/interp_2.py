def program(robot):
    objects = robot.objects()
    block = next(o for o in objects
                 if o.category == "block" and "red" in o.description.split())

    def gap_squared(bowl):
        return sum(max(0, abs(bowl.pos[i] - block.pos[i])
                       - (bowl.size[i] + block.size[i]) / 2) ** 2
                   for i in (0, 1))

    bowl = min((o for o in objects if o.category == "bowl"), key=gap_squared)
    robot.grasp(block)
    robot.place_on(bowl)
