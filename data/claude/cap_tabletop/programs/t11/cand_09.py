def program(robot):
    objs = robot.objects()
    red = [o for o in objs if o.description.lower().split()[:1] == ["red"] and "block" in o.description.lower()]
    block = red[0] if red else next(o for o in objs if "red" in o.description.lower() and o.category == "block")
    bx, by = block.pos[0], block.pos[1]
    bowl = sorted(
        (o for o in objs if "bowl" in o.description.lower()),
        key=lambda b: (b.pos[0] - bx) ** 2 + (b.pos[1] - by) ** 2,
    )[0]
    for attempt in range(3):
        try:
            robot.grasp(block)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(bowl)
