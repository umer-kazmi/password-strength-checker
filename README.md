# Password Checker

A simple python script to check your password strength. Doesn't use any external libraries so it's super easy to run.

## Files

- `main.py` - run this to start the tool
- `checker.py` - the logic for scoring passwords
- `utils.py` - helpers for terminal colors
- `wordlist.txt` - a small sample list of bad passwords

## How to use

```bash
# run it normally (password is visible as you type)
python main.py

# hide your password as you type
python main.py --hide

# check a password straight from the command line
python main.py "MyP@ssw0rd!"

# test it against a custom list of weak passwords
python main.py -w wordlist.txt
```

## How the scoring works

The score goes up to 100.

- 0-19: Weak
- 20-39: Fair
- 40-59: Good
- 60-79: Strong
- 80-100: Very Strong

The code checks for:
- Length 
- Character types (uppercase, symbols, etc.)
- Dictionary/common passwords
- Repeated stuff like "aaa"
- Number/letter sequences like "123" or "abc"

## Requirements
Just Python 3.10 or newer. No pip installs needed.
