def program(robot):
    objects = robot.objects()
    blocks = [o for o in objects if o.category == "block" and o.description == "red block"]
    bowls = [o for o in objects if o.category == "bowl" and o.description == "green bowl"]
    assert len(blocks) == 1 and len(bowls) == 1
    block, bowl = blocks[0], bowls[0]
    assert 0 < block.size[0] < bowl.size[0]
    assert 0 < block.size[1] < bowl.size[1]
    robot.grasp(block)
    robot.place_on(bowl)
