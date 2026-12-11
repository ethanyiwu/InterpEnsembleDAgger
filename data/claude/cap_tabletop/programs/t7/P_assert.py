def program(robot):
    objs = robot.objects()
    ocean_words = ("blue", "cyan", "teal", "turquoise", "aqua", "navy")
    bowls = [o for o in objs if o.category == "bowl" and "yellow" in o.description]
    assert len(bowls) == 1, "expected exactly one yellow bowl"
    bowl = bowls[0]
    blocks = [o for o in objs if o.category == "block"
              and any(w in o.description for w in ocean_words)]
    assert len(blocks) >= 1, "expected at least one ocean-colored block"
    for b in blocks:
        assert b.pos[2] < 0.05, "expected ocean-colored blocks to rest on the table"
    for b in blocks:
        robot.grasp(b)
        robot.place_on(bowl)
