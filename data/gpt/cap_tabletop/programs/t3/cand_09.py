def program(robot):
    labeled = [(o, o.description.lower().replace("-", " ").split())
               for o in robot.objects()]
    bowl = next(o for o, words in labeled
                if "brown" in words and "bowl" in words)
    cool = ("blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender")
    for obj, words in labeled:
        if "block" in words and any(color in words for color in cool):
            robot.grasp(obj)
            robot.place_on(bowl)
