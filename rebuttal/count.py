"""python3 rebuttal/count.py: characters of each response in rebuttal.md (limit 5,000)."""
import re
s = open(__file__.replace("count.py", "rebuttal.md"), encoding="utf-8").read()
for m in re.finditer(r"\n# (General Response|Response to Reviewer \w+)\n(.*?)(?=\n---\n)", s, re.S):
    body = m.group(2).strip()
    print(f"{m.group(1)}: {len(body)} characters, {len(body.split())} words" + ("   OVER" if len(body) > 5000 else ""))
