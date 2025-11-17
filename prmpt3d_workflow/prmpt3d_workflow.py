"""prmpt3d_workflow.py

Models the prmpt3d AI art commission workflow.

This is a conceptual starting point for:
- Intake parsing
- Prompt exploration
- Revision tracking
- Status reporting
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import List


class Status(Enum):
    INTAKE = auto()
    DRAFTING = auto()
    REVISION = auto()
    FINAL = auto()


@dataclass
class Commission:
    client_name: str
    brief: str
    style_keywords: List[str]
    status: Status = Status.INTAKE
    revision_notes: List[str] = field(default_factory=list)


def demo_commission() -> Commission:
    return Commission(
        client_name="Sample Client",
        brief="Cinematic portrait of a Black family in a futuristic city at sunset.",
        style_keywords=["cinematic", "futuristic", "warm light", "family"],
    )


def advance_workflow(comm: Commission) -> Commission:
    """Advance the commission status in a simple way."""
    if comm.status == Status.INTAKE:
        comm.status = Status.DRAFTING
    elif comm.status == Status.DRAFTING:
        comm.status = Status.REVISION
        comm.revision_notes.append("Client wants more emphasis on the skyline and gold tones.")
    elif comm.status == Status.REVISION:
        comm.status = Status.FINAL
    return comm


def main() -> None:
    comm = demo_commission()
    print("Initial:", comm.status)

    comm = advance_workflow(comm)
    print("After drafting:", comm.status)

    comm = advance_workflow(comm)
    print("After revision:", comm.status)
    print("Revision notes:", comm.revision_notes)

    comm = advance_workflow(comm)
    print("Final status:", comm.status)


if __name__ == "__main__":
    main()
