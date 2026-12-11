def program(robot):
    warm = {"yellow", "orange", "gold", "golden", "amber"}
    objs = robot.objects()
    words = lambda o: set(o.description.lower().replace("-", " ").split())
    bowls = [o for o in objs if "bowl" in words(o) and "blue" in words(o)]
    if not bowls:
        return
    target = bowls[0]
    todo = [o for o in objs if "block" in words(o) and words(o) & warm]
    gx, gy, _ = robot.gripper_pos()
    todo.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    for blk in todo:
        attempts = 0
        while attempts < 3:
            attempts += 1
            try:
                robot.grasp(blk)
                robot.place_on(target)
                break
            except Exception:
                pass
