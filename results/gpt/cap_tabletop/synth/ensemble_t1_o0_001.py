def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))

    warm = {"brown", "orange", "pink", "red", "yellow"}
    blocks = (o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split()))
    for block in sorted(blocks, key=lambda o: (o.description.lower(), o.pos)):
        robot.grasp(block)
        robot.place_on(bowl)
