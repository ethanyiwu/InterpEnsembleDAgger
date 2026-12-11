def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if o.category == "bowl"
             and o.description.lower().strip() in ("gray bowl", "grey bowl")]
    assert len(bowls) == 1, "Expected exactly one gray bowl"

    warm = {"red", "orange", "yellow", "pink", "brown"}
    known = warm | {"blue", "green", "cyan", "purple", "black", "white",
                    "gray", "grey"}
    targets = []
    for obj in objects:
        if obj.category == "block":
            colors = set(obj.description.lower().split()) & known
            assert len(colors) == 1, "Block color must be unambiguous"
            if colors & warm:
                targets.append(obj)

    for obj in targets:
        robot.grasp(obj)
        robot.place_on(bowls[0])
