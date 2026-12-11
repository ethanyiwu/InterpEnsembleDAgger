def program(robot):
    objects = robot.objects()
    red = {"red", "crimson", "maroon", "scarlet", "burgundy", "ruby", "vermilion"}
    green = {"green", "lime", "olive", "emerald", "mint", "sage", "chartreuse"}
    block = next(o for o in objects if o.category == "block"
                 and red.intersection(o.description.lower().replace("-", " ").split()))
    bowl = next(o for o in objects if o.category == "bowl"
                and green.intersection(o.description.lower().replace("-", " ").split()))
    robot.grasp(block)
    robot.place_at(bowl.pos[0], bowl.pos[1])
