def program(robot):
    warm = {"red", "orange", "yellow", "pink", "magenta", "gold", "golden", "brown",
            "maroon", "crimson", "amber", "coral", "scarlet", "peach", "salmon"}
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    target = None
    for b in bowls:
        words = set(b.description.lower().replace("-", " ").split())
        if words & {"gray", "grey"}:
            target = b
            break
    if target is None:
        return
    blocks = [o for o in objs if o.category == "block"
              and set(o.description.lower().replace("-", " ").split()) & warm]
    gx, gy, _ = robot.gripper_pos()
    blocks.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    for blk in blocks:
        for attempt in range(3):
            try:
                robot.grasp(blk)
                robot.place_on(target)
                break
            except Exception:
                continue
