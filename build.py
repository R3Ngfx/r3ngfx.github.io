import os
import re

templates = []

def substitute_in_directory(dir):
    for f in os.listdir(dir):
        if not f.endswith(".html"):
            continue
        f = dir+"/" +f
        file = open(f, "r", encoding="utf-8")
        contents = file.read()
        file.close()
        file = open(f, "wb")
        for t in templates:
            toSub = f"<!-- {t[0]} start -->((.|\\n)*)<!-- {t[0]} end -->"
            contents = re.sub(toSub, t[1], contents)
            if re.compile(toSub).search(contents) != None:
                print(f"Added {t[0]} template to {f}")
        file.write(contents.encode("utf-8"))
        file.close()
    return

for t in os.listdir("templates"):
    templates.append([t[0:-5], open(f"templates/{t}").read()[0:-1]])

substitute_in_directory(".")
substitute_in_directory("blog")
substitute_in_directory("projects")
substitute_in_directory("es")
