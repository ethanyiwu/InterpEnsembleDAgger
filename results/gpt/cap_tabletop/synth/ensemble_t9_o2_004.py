def program(robot):
    objects = robot.objects()
    bowl = next((obj for obj in objects
                 if obj.category == "bowl"
                 and "pink" in obj.description.lower().split()), None)
    if bowl is None:
        return

    blocks = [obj for obj in objects
              if obj.category == "block"
              and {"brown", "green"}.intersection(obj.description.lower().split())]
    for block in sorted(blocks, key=lambda obj: obj.description.lower()):
        robot.grasp(block)
        robot.place_on(bowl)
