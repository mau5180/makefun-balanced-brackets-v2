"""Entry program."""

import os, sys, select
def read_input():
    for p in ["/input/input.txt","/input/data.txt","/input/test.txt","input.txt","data.txt"]:
        if os.path.isfile(p):
            return open(p, encoding="utf-8").read()
    if os.path.isdir("/input"):
        for n in sorted(os.listdir("/input")):
            p = os.path.join("/input", n)
            if os.path.isfile(p):
                return open(p, encoding="utf-8").read()
    try:
        if select.select([sys.stdin], [], [], 0)[0]:
            return sys.stdin.read()
    except Exception:
        pass
    return ""
def write_output(text):
    for d in ["/output", "."]:
        try:
            os.makedirs(d, exist_ok=True)
            for n in ["output.txt", "entry.txt"]:
                with open(os.path.join(d, n), "w", encoding="utf-8") as f:
                    f.write(text)
        except OSError:
            pass
    sys.stdout.write(text)


def solve(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    out = []
    for line in text.splitlines():
        stack, ok = [], True
        for c in line:
            if c in "([{":
                stack.append(c)
            elif c in pairs:
                if not stack or stack.pop() != pairs[c]:
                    ok = False; break
        out.append("true" if ok and not stack else "false")
    return "\n".join(out) + ("\n" if out else "")
if __name__ == "__main__":
    write_output(solve(read_input()))

