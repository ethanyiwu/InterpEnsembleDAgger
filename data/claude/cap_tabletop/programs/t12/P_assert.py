def program(robot):
    objs = robot.objects()
    reds = [o for o in objs if o.category == "block" and o.description == "red block"]
    greens = [o for o in objs if o.category == "bowl" and o.description == "green bowl"]
    assert len(reds) == 1, "expected exactly one red block"
    assert len(greens) == 1, "expected exactly one green bowl"
    block, bowl = reds[0], greens[0]
    # the block must be free on the table (not already in/stacked somewhere unexpected)
    assert block.pos[2] < 0.05, "red block is not resting on the table"
    # nothing should be sitting inside the green bowl that would block placement
    for o in objs:
        if o is bowl or o is block:
            continue
        inside = (abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                  and abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)
        assert not inside, "green bowl is occupied by " + o.description
    robot.grasp(block)
    robot.place_on(bowl)
