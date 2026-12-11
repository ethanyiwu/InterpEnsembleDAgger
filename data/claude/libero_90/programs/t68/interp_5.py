def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug"]
    plates = [o for o in objs if o.category == "plate"]
    target = min(plates, key=lambda p: p.pos[1])

    yellow = next((m for m in mugs if "yellow" in m.description.lower()), None)
    whites = [m for m in mugs if "white" in m.description.lower() and m is not yellow]
    white = next((m for m in whites if "yellow" not in m.description.lower()), whites[0] if whites else None)

    for mug in (yellow, white):
        if mug is None:
            continue
        robot.grasp(mug)
        robot.place_on(target)
