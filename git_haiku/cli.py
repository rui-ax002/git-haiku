"""
Command Line Interface for git-haiku.
"""

import argparse
import os
from git_haiku.generator import generate_haiku
from git_haiku.ascii_art import print_banner_haiku

def main():
    parser = argparse.ArgumentParser(
        description="Transform your git commits and code changes into poetic Zen haikus."
    )
    parser.add_argument(
        "-t", "--text",
        type=str,
        help="Custom text or commit message to base the haiku on."
    )
    parser.add_argument(
        "-j", "--json",
        action="store_true",
        help="Output the haiku in JSON format."
    )

    args = parser.parse_args()

    repo_name = os.path.basename(os.getcwd())
    haiku = generate_haiku(args.text)

    if args.json:
        import json
        print(json.dumps({"repository": repo_name, "haiku": haiku}, indent=2))
    else:
        print_banner_haiku(haiku, repo_name)

if __name__ == "__main__":
    main()
