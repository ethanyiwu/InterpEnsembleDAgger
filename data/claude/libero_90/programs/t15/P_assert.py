def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    assert len(bowls) == 3, f"expected exactly 3 black bowls, found {len(bowls)}"

    cabinets = [f for f in robot.fixtures() if f.category == "cabinet" or "cabinet" in f.description.lower()]
    assert len(cabinets) == 1, f"expected exactly 1 cabinet, found {len(cabinets)}"
    cabinet = cabinets[0]

    def d(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    # The two bowls farthest apart are the ends; the remaining one is the middle.
    pairs = sorted(
        [(d(bowls[i], bowls[j]), i, j) for i in range(3) for j in range(i + 1, 3)],
        reverse=True,
    )
    (dmax, i, j), (dnext, _, _) = pairs[0], pairs[1]
    assert dmax - dnext > 0.02, "ends of the bowl row are ambiguous; cannot tell which bowl is in the middle"
    k = 3 - i - j
    a, b, mid = bowls[i], bowls[j], bowls[k]

    # Check the middle bowl actually lies between the two end bowls along their axis.
    ax, ay = b.pos[0] - a.pos[0], b.pos[1] - a.pos[1]
    t = ((mid.pos[0] - a.pos[0]) * ax + (mid.pos[1] - a.pos[1]) * ay) / (ax * ax + ay * ay)
    assert 0.15 < t < 0.85, f"middle bowl is not clearly between the other two (t={t:.2f})"

    # The middle bowl should also be the one closest to the centroid of the three.
    cx = sum(o.pos[0] for o in bowls) / 3
    cy = sum(o.pos[1] for o in bowls) / 3
    closest = min(bowls, key=lambda o: math.hypot(o.pos[0] - cx, o.pos[1] - cy))
    assert closest is mid, "middle-by-ends and middle-by-centroid disagree"

    robot.grasp(mid)
    robot.place_on(cabinet)
