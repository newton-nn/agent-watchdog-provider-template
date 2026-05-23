"""Post-generation hook for agent-watchdog-provider-template.

Runs after cookiecutter generates the project scaffold.
"""

from __future__ import annotations

import os
import sys


def main() -> None:
    """Validate the generated project structure."""
    project_dir = os.getcwd()

    # Ensure src package exists
    package_dir = os.path.join(
        project_dir, "src", "{{ cookiecutter.package_name }}")
    if not os.path.isdir(package_dir):
        print("ERROR: package directory not created", file=sys.stderr)
        sys.exit(1)

    print()
    print("✅ Provider scaffold generated successfully!")
    print()
    print("Next steps:")
    print("  1. cd {{ cookiecutter.provider_slug }}")
    print("  2. pip install -e '.[dev]'")
    print("  3. Implement your adapter logic in src/{{ cookiecutter.package_name }}/adapter.py")
    print("  4. Run contract tests: pytest")
    print()


if __name__ == "__main__":
    main()
