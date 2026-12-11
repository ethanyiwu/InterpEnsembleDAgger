def program(robot):
    warm = {"red", "orange", "yellow", "pink", "magenta", "gold", "golden", "brown",
            "maroon", "crimson", "amber", "coral", "scarlet", "peach", "salmon"}
    objs = robot.objects()

    def words(o):
        return set(o.description.lower().replace("-", " ").split())

    bowls = [o for o in objs if o.category == "bowl"]
    target = next((b for b in bowls if words(b) & {"gray", "grey"}), None)
    if target is None:
        return

    blocks = [o for o in objs if o.category == "block" and words(o) & warm]
    gx, gy, _ = robot.gripper_pos()
    blocks.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(target)
                break
            except Exception:
                continue
