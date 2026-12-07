import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from shutil import copyfile

import render


def main():
    repo_root = os.path.dirname(os.path.abspath(__file__))
    output_dir = "/output"
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    rendered = os.path.join(repo_root, "entry.png")
    destination = os.path.join(output_dir, "entry.png")

    try:
        result = render.render(rendered)
        details = (
            f"{result['story_count']} stories; "
            f"date split 7 DEC/6 DEC/5 DEC: "
            f"{result['date_counts']['7 DEC']}/{result['date_counts']['6 DEC']}/"
            f"{result['date_counts']['5 DEC']}; "
            f"wrapped: {result['wrapped_story_count']}; "
            f"ellipsized: {result['ellipsized_count']}"
        )
    except Exception:
        copyfile(os.path.join(repo_root, "entry.png"), destination)
        os.chmod(destination, 0o644)
        print(f"Copied committed fallback image to {destination}")
        return

    copyfile(rendered, destination)
    os.chmod(destination, 0o644)
    print(f"Copied {details} to {destination}")


if __name__ == "__main__":
    main()
