# Entry for "The Funniest One-Line Out-of-Office Auto-Reply"
# (make.fun). Running this file emits one auto-reply line: printed
# to stdout and, when the judging sandbox provides /input or
# /output, also saved as entry.txt.
import os

# The reply admits the sender is ignoring email from another
# timezone and invites urgent senders to panic quietly meanwhile.
# One line, well under the 200-character gate.
ENTRY = (
    "I'm out of office until Monday, bravely ignoring email in a "
    "different timezone; if it's urgent, please panic quietly and "
    "I'll join you when I return."
)


def emit() -> None:
    """Write the entry where the harness expects it, then echo it."""
    if os.path.isdir("/output") or os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    emit()
