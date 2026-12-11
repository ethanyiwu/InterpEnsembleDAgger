def program(robot):
    objects = robot.objects()
    blocks = [o for o in objects
              if o.category == "block" and "red" in o.description.lower().split()]
    bowls = [o for o in objects if o.category == "bowl"]
    assert len(blocks) == 1, "Expected exactly one red block"
    assert bowls, "Expected at least one bowl"
    block = blocks[0]
    distances = [sum((b.pos[i] - block.pos[i]) ** 2 for i in range(3))
                 for b in bowls]
    assert all(math.isfinite(d) for d in distances), "Invalid positions"
    nearest = min(distances)
    assert distances.count(nearest) == 1, "Closest bowl is ambiguous"
    bowl = bowls[distances.index(nearest)]
    robot.grasp(block)
    robot.place_on(bowl)
