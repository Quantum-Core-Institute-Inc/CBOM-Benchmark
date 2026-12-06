"""Shared scope for the shipped corpus and its separately scored fixtures."""

# Remove a directory when its findings are promoted into the primary answer key.
UNPROMOTED = ("corpus/apps/", "corpus/deps/liblink/", "corpus/images/", "corpus/ownership/")


def is_unpromoted(path: str) -> bool:
    """Match canonical corpus-relative file paths at a directory boundary."""
    return path.startswith(UNPROMOTED)
