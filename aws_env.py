"""Load AWS credentials from Cursor Cloud environment variables."""

from __future__ import annotations

import os
from collections.abc import Mapping

_REQUIRED = ("AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY")


def load_aws_env() -> Mapping[str, str]:
    """Source AWS credentials from the process environment.

    Expects ``AWS_ACCESS_KEY_ID`` and ``AWS_SECRET_ACCESS_KEY`` to be set via
    Cursor Cloud environment variables or runtime secrets. Sets
    ``AWS_DEFAULT_REGION`` to ``us-east-1`` when no region is configured.
    """
    missing = [name for name in _REQUIRED if not os.environ.get(name)]
    if missing:
        raise RuntimeError(
            "Missing AWS credentials in environment: "
            + ", ".join(missing)
            + ". Add them as Cursor Cloud environment variables or runtime secrets."
        )

    if not os.environ.get("AWS_DEFAULT_REGION") and not os.environ.get("AWS_REGION"):
        os.environ["AWS_DEFAULT_REGION"] = "us-east-1"

    return os.environ
