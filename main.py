import os

# One line, at most 199 characters: the "your session has expired, please
# log in again" notice, rewritten to hurt funny. The joke is the betrayal:
# the work you did not save did not just vanish, it left you for someone
# else -- and the punchline lands on the last three words.
LINE = "Your session has expired. Please log in again \u2014 your unsaved work has already moved on and is seeing other users."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
