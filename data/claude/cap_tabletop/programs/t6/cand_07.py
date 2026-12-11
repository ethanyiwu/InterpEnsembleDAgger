def program(robot):
    def words(o):
        return set(o.description.lower().replace("-", " ").split())

    ocean = {"blue", "cyan", "teal", "turquoise", "aqua", "navy", "azure", "cerulean"}
    objs = robot.objects()
    bowls = [o for o in objs if "bowl" in words(o) or o.category == "bowl"]
    target = next((o for o in bowls if "yellow" in words(o)), None)
    if target is None:
        return
    blocks = [o for o in objs if o is not target
              and ("block" in words(o) or o.category == "block")
              and words(o) & ocean]
    gx, gy, _ = robot.gripper_pos()
    blocks.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(target)
                break
            except PrimitiveError:
                continue
