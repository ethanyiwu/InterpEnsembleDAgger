def program(robot):
    COOL = {"blue", "cyan", "green", "purple", "teal", "turquoise", "navy", "violet", "indigo"}
    NOT_COOL = {"red", "orange", "yellow", "pink", "brown", "gray", "grey", "white", "black", "gold", "beige", "tan"}

    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and o.description == "brown bowl"]
    assert len(bowls) == 1, "expected exactly one brown bowl"
    bowl = bowls[0]

    blocks = [o for o in objs if o.category == "block"]
    assert len(blocks) > 0, "expected at least one block"
    for b in blocks:
        words = b.description.split()
        assert len(words) == 2 and words[1] == "block", "unexpected block description: " + b.description
        assert words[0] in COOL or words[0] in NOT_COOL, "unknown block color: " + words[0]

    cool = [b for b in blocks if b.description.split()[0] in COOL]
    assert len(cool) > 0, "expected at least one cool-colored block"

    for b in cool:
        robot.grasp(b)
        robot.place_on(bowl)
