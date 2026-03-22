import sys

# force utf-8 for windows terminal support
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# some color codes
RESET  = "\033[0m"
BOLD   = "\033[1m"
RED    = "\033[91m"
YELLOW = "\033[93m"
CYAN   = "\033[96m"
GREEN  = "\033[92m"
BLUE   = "\033[94m"
GREY   = "\033[90m"

def colour_for_label(label: str) -> str:
    return {
        "Weak":        RED,
        "Fair":        YELLOW,
        "Good":        CYAN,
        "Strong":      GREEN,
        "Very Strong": BLUE,
        "No Password": GREY,
    }.get(label, RESET)

def strength_bar(score: int, width: int = 20) -> str:
    # returns a colored bar depending on score
    filled = round(score / 100 * width)
    empty  = width - filled

    if score < 20:
        colour = RED
    elif score < 40:
        colour = YELLOW
    elif score < 60:
        colour = CYAN
    elif score < 80:
        colour = GREEN
    else:
        colour = BLUE

    bar = colour + "#" * filled + GREY + "-" * empty + RESET
    return f"[{bar}] {score}/100"

def print_result(result: dict) -> None:
    # spits out the text to the terminal
    label  = result["label"]
    colour = colour_for_label(label)

    print()
    print(f"  Strength : {colour}{BOLD}{label}{RESET}")
    print(f"  Score    : {strength_bar(result['score'])}")

    if result["issues"]:
        print(f"\n  {RED}Issues:{RESET}")
        for issue in result["issues"]:
            print(f"    {GREY}*{RESET} {issue}")

    if result["tips"]:
        print(f"\n  {CYAN}Tips:{RESET}")
        for tip in result["tips"]:
            print(f"    {GREY}->{RESET} {tip}")

    if not result["issues"]:
        print(f"\n  {GREEN}Looks good! No issues found.{RESET}")

    print()
