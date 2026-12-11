def program(robot):
    warm_hues = {"red", "orange", "yellow", "pink", "magenta", "gold", "brown",
                 "maroon", "crimson", "amber", "coral", "scarlet", "peach", "salmon"}
    bowls = [o for o in robot.objects() if o.category == "bowl"]
    target = min(bowls, key=lambda b: 0 if set(b.description.lower().split()) & {"gray", "grey"} else 1)
    blocks = [o for o in robot.objects() if o.category == "block"
              and o.description.lower().split()[0] in warm_hues]
    gx, gy, _ = robot.gripper_pos()
    blocks.sort(key=lambda b: math.hypot(b.pos[0] - gx, b.pos[1] - gy))
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(target)
                break
            except Exception:
                continue
