"""Hello-world entry point proving the shared environment works end to end."""

ASSIGNMENT_TITLES: dict[str, str] = {
    "INL1": "Comparison of supervised models (FIFA 18)",
    "INL2": "Unsupervised market segmentation",
    "INL3": "Neural networks and deep learning (MNIST)",
}


def build_greeting(assignment_id: str) -> str:
    """Build the hello-world greeting of one assignment.

    Args:
        assignment_id: Assignment identifier, one of ``INL1``, ``INL2``, ``INL3``.

    Returns:
        A one-line greeting naming the assignment and its topic.

    Raises:
        ValueError: If ``assignment_id`` is not a known assignment.
    """
    if assignment_id not in ASSIGNMENT_TITLES:
        known = ", ".join(ASSIGNMENT_TITLES)
        msg = f"Unknown assignment {assignment_id!r}; expected one of: {known}"
        raise ValueError(msg)
    return f"Hello from DVA263 {assignment_id}: {ASSIGNMENT_TITLES[assignment_id]}"
