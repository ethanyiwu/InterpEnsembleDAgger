def program(robot):
    sun_colors = ("yellow", "orange", "gold", "golden")
    objs = robot.objects()
    bowl = next((o for o in objs if o.category == "bowl" and "blue" in o.description.lower()), None)
    if bowl is None:
        return
    blocks = [o for o in objs if o.category == "block"
              and any(c in o.description.lower() for c in sun_colors)]
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(bowl)
