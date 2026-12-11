def program(robot):
    green_words = {"green", "forest", "olive", "lime", "emerald", "moss", "jade", "sage", "teal"}
    objs = robot.objects()

    def words(o):
        return set(o.description.lower().replace("-", " ").split())

    bowls = [o for o in objs if o.category == "bowl" and ("pink" in words(o) or "magenta" in words(o))]
    if not bowls:
        return
    bowl = bowls[0]

    targets = [o for o in objs if o.category == "block" and words(o) & green_words]
    gx, gy, _ = robot.gripper_pos()
    targets.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    for blk in targets:
        attempts = 0
        while attempts < 3:
            attempts += 1
            try:
                robot.grasp(blk)
            except Exception:
                continue
            try:
                robot.place_on(bowl)
                break
            except Exception:
                continue
