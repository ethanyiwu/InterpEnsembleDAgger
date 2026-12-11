def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]

    axis = 0 if bowl.size[0] >= bowl.size[1] else 1
    offset = 0
    if len(blocks) > 1:
        half_width = max(block.size[axis] for block in blocks) / 2
        offset = min(half_width + 0.001, bowl.size[axis] / 6)

    for i, block in enumerate(blocks):
        target = list(bowl.pos[:2])
        target[axis] += offset if i % 2 == 0 else -offset
        robot.grasp(block)
        robot.place_at(*target)
