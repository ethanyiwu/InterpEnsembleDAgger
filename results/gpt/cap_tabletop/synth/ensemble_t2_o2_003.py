def program(robot):
    objects = robot.objects()
    bowl = next(obj for obj in objects
                if obj.category == "bowl" and "brown" in obj.description.lower().split())
    cool = {"blue", "cyan", "green"}
    blocks = [obj for obj in objects
              if obj.category == "block"
              and cool.intersection(obj.description.lower().replace("-", " ").split())]
    for block in sorted(blocks, key=lambda obj: obj.pos):
        robot.grasp(block)
        robot.place_on(bowl)
