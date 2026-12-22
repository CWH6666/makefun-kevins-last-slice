"""Title: Kevin's Last Slice

Drafts considered (GPT multi-draft, critique, judge rounds directed by me):
1. It's 2 a.m. Fourteenth pull on my handle tonight. Cherry. Cherry.
   Half an onion. - slot-machine rhythm, needs the title to explain it.
2. Easy with my door. It's 2 a.m. That lasagna has to be up at six to
   train the new milk. - original little world, slower first read.
3. I'm set to 37 degrees. Am I doing the hallway now too? - economical,
   but open-door complaints are crowded territory.
4. Winner below: the disappearing birthday message tells the whole
   story, and the fridge's last job is keeping one letter cold.

Revision note: first draft said "At bedtime I had HAPPY BIRTHDAY,
KEVIN"; "At midnight that cake said" pins the timeline to the 2 a.m.
visit and lets "keeping the N cold" land as the final image.
"""

import os
from pathlib import Path

ENTRY = (
    "Another sliver? At midnight that cake said HAPPY BIRTHDAY, KEVIN. "
    "It's 2 a.m. and I'm keeping the N cold."
)
LIMIT = 139


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {LIMIT}, the N is still cold)")


if __name__ == "__main__":
    main()
