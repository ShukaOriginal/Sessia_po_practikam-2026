#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys

from config.vendor import setup_vendor_path


def main():
    """Run administrative tasks."""
    setup_vendor_path()
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Install dependencies from requirements.txt "
            "or place them in .vendor / ~/codex_django_vendor."
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
