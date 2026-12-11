def program(robot):
    objects = robot.objects()
    bowl = next((obj for obj in objects if obj.category == "bowl"
                 and "brown" in obj.description.lower().split()), None)
    if bowl is None:
        return

    cool = {"blue", "cyan", "green", "purple", "teal", "violet", "indigo", "turquoise"}
    blocks = [obj for obj in objects if obj.category == "block"
              and cool.intersection(obj.description.lower().split())]

    x, y, _ = bowl.pos
    dx, dy = (0.17 * size for size in bowl.size[:2])
    spots = [(0, 0)]
    if len(blocks) == 2:
        spots = [(-dx, 0), (dx, 0)]
    elif len(blocks) > 2:
        spots = [(-dx, -dy), (dx, dy), (-dx, dy), (dx, -dy)]

    for i, block in enumerate(blocks):
        ox, oy = spots[i % len(spots)]
        robot.grasp(block)
        robot.place_at(x + ox, y + oy)
