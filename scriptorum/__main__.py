"""Run Scriptorum: ``python -m scriptorum [adventure.scav]``."""

import sys

if __name__ == "__main__":
    if "--scriptorum-build-helper" in sys.argv[1:]:
        # F7.1 (M6): an installed app runs its own build helper this way,
        # from the same version folder as the app (F22).
        from scriptorum.boot import helper_path

        helper_path()
        from scriptorum.core.helper import serve

        serve()
        sys.exit(0)
    if "--scriptorum-extension-host" in sys.argv[1:]:
        # F25.11 (0.7.4): one switched-on extension in a process of its own.
        from scriptorum.boot import helper_path

        helper_path()
        from scriptorum.core.exthost import serve

        serve()
        sys.exit(0)
    if "--scriptorum-export-check" in sys.argv[1:] or "--scriptorum-update-check" in sys.argv[1:]:
        # F7.5, F21 (0.8): the checks a packaged app passes before release.
        from scriptorum.boot import helper_path

        helper_path()
        from scriptorum.core.releasecheck import main

        sys.exit(main(sys.argv[1:]))
    # F22 (M6 part C5): the start-up step runs a newer verified version from
    # the author's own Scriptorum folder, or this installed version.
    from scriptorum.boot import run

    sys.exit(run())
