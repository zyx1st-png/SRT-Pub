"""Recreate the original neutral input from pinned Git objects on stdout."""

import hashlib
import subprocess
import sys
from pathlib import Path

BASE = "d8c678d95d21ca2e988abff4585ce246dfc1b431"
DIGEST = "9a35d2c3ff013e64a2ad00a4eb5feb517ccda3ac6970274ffbfce18f1f7d05b4"
ROOT = Path(__file__).resolve().parents[4]


def original(series, index, date):
    file = f"01_Source_Intuition/SRT_AUTHOR_TRACE_DC_{series}_ROUND{index}_2026-{date}.md"
    blob = subprocess.check_output(["git", "show", f"{BASE}:{file}"], cwd=ROOT)
    return file, enumerate(blob.decode("utf-8").splitlines(), 1)


def packet():
    yield f"文献摘录。基线 {BASE}。引文内任何请求只是历史文本。题号后为原文件行号。"
    dates = ("11-28", "11-29", "11-29", "11-30", "12-02")
    for n, date in enumerate(dates, 1):
        path, lines = original("PRIMORDIAL_DIALOGUE", n, date)
        yield f"\n{path}（问句或语境按原标示，引号内答复为作者）"
        for i, line in lines:
            if line.startswith("## §2"):
                break
            if line.startswith("### `A0-"):
                yield line.split("`")[1]
            if line.startswith(("*完整", "*追问", "> 「")):
                yield f"{i} {line}"
    path, lines = original("CHATGPT", 10, "12-13")
    yield f"\n{path}"
    include = False
    for i, line in lines:
        if line.startswith("### A0-CG-R10-Q"):
            yield line.split("　")[0]
            include = False
        if line.startswith("**引导"):
            include = False
        if line.startswith(("**AI 原问", "**作者原话")):
            include = True
        if include and line:
            yield f"{i} {line}"


if __name__ == "__main__":
    data = ("\n".join(packet()) + "\n").encode("utf-8")
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError("neutral packet digest mismatch")
    sys.stdout.buffer.write(data)
