"""Seven-Day Desk-Break Plan entry.

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt. Print-only runner: it reads and writes no file in the
working directory, only the absolute output path.
"""

import os

PLAN = (
    "A week of desk breaks. Each day is 5 minutes, no equipment. "
    "Sit tall, feet flat. Every move is gentle: never bounce, never "
    "force, stop if it hurts.\n"
    "Mon 10:00 Neck: tilt ear to shoulder, 15s each side. Eyes: gaze "
    "20 ft away 20s. Shoulders: roll back x10. Breath: in 4, out 6, x4.\n"
    "Tue 11:00 Chin: tucks x10, 3s hold. Eyes: close 20s, blink slowly "
    "x5. Back: squeeze blades 5s x5. Breath: in 4, out 6, x4.\n"
    "Wed 10:00 Wrists: circles x10 each way. Eyes: gaze far 20s. Core: "
    "sit tall, belly in 10s x3. Breath: in 4, out 6, x4.\n"
    "Thu 15:00 Shoulders: shrugs 5s x5. Eyes: closed, slow rolls x5. "
    "Chest: arms back, hold 10s. Breath: in 4, out 6, x4.\n"
    "Fri 11:00 Neck: slow turns 30s each side. Eyes: gaze far 20s. "
    "Stand: reach up 10s x2. Breath: in 4, out 6, x4.\n"
    "Sat 10:00 Neck: tilts 15s each side. Eyes: close 20s. Twist: "
    "seated, gentle, 10s each side. Breath: in 4, out 6, x4.\n"
    "Sun 15:00 Reset: chin tucks x10. Eyes: gaze far 20s. Posture: "
    "rolls x10. Breath: in 4, out 6, x6."
)


def main():
    # Gate: the scorer only accepts UTF-8 text of 1 to 1000 chars.
    assert 1 <= len(PLAN) <= 1000, f"plan is {len(PLAN)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PLAN)
    print(f"wrote {len(PLAN)} chars to {path}")


if __name__ == "__main__":
    main()
