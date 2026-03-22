import sys
import os
import argparse
import getpass

from checker import check_strength, load_wordlist
from utils import print_result, BOLD, RESET, BLUE, GREY, GREEN

BANNER = f"""
{BLUE}{BOLD}----------------------------------
      Password Checker
----------------------------------{RESET}
{GREY}Type a password to check its strength.
Type 'quit' or press Ctrl+C to exit.{RESET}
"""

def parse_args():
    parser = argparse.ArgumentParser(description="A script to check password strength.")
    parser.add_argument("password", nargs="?", help="Password to check (optional).")
    parser.add_argument(
        "-w", "--wordlist",
        metavar="FILE",
        help="Path to a custom wordlist file.",
    )
    parser.add_argument(
        "--hide",
        action="store_true",
        help="Hide password while typing (default is off).",
    )
    return parser.parse_args()

def run_check(password: str, wordlist: set) -> None:
    result = check_strength(password, wordlist)
    print_result(result)

def main():
    # enable colors on windows terminal if needed
    if sys.platform == "win32":
        os.system("")

    args = parse_args()

    # load custom wordlist
    wordlist: set = set()
    if args.wordlist:
        wordlist = load_wordlist(args.wordlist)
        print(f"{GREY}Loaded {len(wordlist)} words from '{args.wordlist}'.{RESET}")

    # check single password if passed
    if args.password:
        run_check(args.password, wordlist)
        return

    # run the loop
    print(BANNER)
    while True:
        try:
            if args.hide:
                password = getpass.getpass("  Enter password (hidden): ").strip()
            else:
                password = input("  Enter password: ").strip()
        except (KeyboardInterrupt, EOFError):
            print(f"\n{GREEN}Bye!{RESET}")
            break

        if password.lower() in ("quit", "exit", "q"):
            print(f"{GREEN}Bye!{RESET}")
            break

        run_check(password, wordlist)

if __name__ == "__main__":
    main()
