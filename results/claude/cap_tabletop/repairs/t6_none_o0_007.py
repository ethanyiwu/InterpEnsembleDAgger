def program(robot):
    primary = ("blue", "navy", "azure", "cerulean")
    secondary = ("cyan", "teal", "turquoise", "aqua", "sea")
    objs = robot.objects()
    bowl = next((o for o in objs if o.category == "bowl" and "yellow" in o.description.lower()), None)
    if bowl is None:
        return
    blocks = [o for o in objs if o.category == "block"
              and any(c in o.description.lower() for c in primary)]
    if not blocks:
        blocks = [o for o in objs if o.category == "block"
                  and any(c in o.description.lower() for c in secondary)]
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(bowl)
                break
            except PrimitiveError:
                pass
