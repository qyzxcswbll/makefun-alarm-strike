# Joke: the alarm clock finally snaps after years of snooze abuse.
# It frames sleeping in as a strike, not a malfunction.
# Specific details (time, snoozes, coffee maker) sell the excuse.
import os
LINE = "I've screamed at 6:30 for three years while you snoozed me nine times and blamed me anyway, so this morning I unionized with your coffee maker and we both slept in."
print(LINE)
try:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w") as f:
        f.write(LINE + "\n")
except OSError:
    pass
