"""One line, called in sick, with three witnesses for the defence.

Entry for the make.fun bounty 'One Line: The Funniest Excuse for
Calling in Sick' (lively-pika-32-2693, December 2026 run). The
brief asks for the single funniest one-line excuse for calling
in sick to work, at most 160 characters, judged head to head
on which excuse lands the hardest.

This entry builds the excuse as a tiny courtroom collapse. The
caller woke up fluent only in cough, which is a language problem
no meeting can survive. The thermometer has filed for overtime,
which means the fever has unionised. And the bed has legally
adopted the caller for the day, which settles the custody
question: work cannot have them, the paperwork is done.

The line is 131 characters, inside the 160 limit, and every
clause escalates the same joke: the body, the instruments, and
the furniture have all voted, and the vote was not close.
"""

from pathlib import Path

ENTRY = (
    "I can't come in - I woke up fluent only in cough, my thermometer "
    "filed for overtime, and my bed has legally adopted me for the day."
)


def excuse_holds(line: str) -> bool:
    """Verify the line is one clean, complete sick-call excuse.

    The line has to fit the brief's hard limits: a single line
    with no newline inside it, at most 160 characters long, and
    addressed to the workplace it is escaping, opening with the
    refusal itself. It also has to keep the three escalating
    witnesses that make the joke land: the cough fluency, the
    thermometer's overtime claim, and the bed's legal adoption,
    because an excuse with only one alibi is just a symptom.
    """
    return (
        "\n" not in line
        and 0 < len(line) <= 160
        and line.startswith("I can't come in")
        and "fluent only in cough" in line
        and "legally adopted me" in line
    )


def witness_count() -> int:
    """Count the independent witnesses backing this sick call.

    There are exactly three: the cough, which testifies in its
    own language; the thermometer, which has paperwork; and the
    bed, which has custody. Three witnesses is the minimum for
    an excuse to count as a verdict rather than a request, and
    this caller arrived with all three already sworn in.
    """
    return sum(
        phrase in ENTRY
        for phrase in ("cough", "thermometer", "bed has legally")
    )


def custody_clause() -> str:
    """Return the closing clause, from 'and my bed' onward.

    Keeping the custody clause as its own slice makes it easy
    to check that a later edit never trims the punchline away:
    the adoption has to close the line, because once the bed
    has legal custody there is nothing left for a manager to
    argue with, and the excuse becomes unanswerable.
    """
    return ENTRY[ENTRY.index("and my bed"):]


def main() -> None:
    assert excuse_holds(ENTRY), "the sick-call excuse must hold"
    assert witness_count() == 3  # cough, thermometer, and bed
    assert custody_clause().startswith("and my bed has legally adopted")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
