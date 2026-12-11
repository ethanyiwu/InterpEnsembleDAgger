def program(robot):
    ocean = ("blue", "cyan", "teal", "navy", "aqua", "turquoise")
    bowl = next(o for o in robot.objects()
                if o.category == "bowl" and "yellow" in o.description.lower())
    blocks = [o for o in robot.objects()
              if o.category == "block" and any(c in o.description.lower() for c in ocean)]
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(bowl)
                break
            except PrimitiveError:
                continue
