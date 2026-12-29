import subprocess
import re
import random

# Zen Haiku templates based on git themes (5-7-5 syllables)
THEMES = {
    "fix": [
        ("Silent bugs depart,", 5),
        ("Tests turn green in morning light,", 7),
        ("Peace returns to main.", 5)
    ],
    "feat": [
        ("New branches unfold,", 5),
        ("Code blooms bright like cherry flowers,", 7),
        ("Feature comes to life.", 5)
    ],
    "refactor": [
        ("Messy code smoothed down,", 5),
        ("Rivers of logic flow clean,", 7),
        ("Beauty in the stream.", 5)
    ],
    "docs": [
        ("Words guide future minds,", 5),
        ("Ink on digital parchment,", 7),
        ("Knowledge shared and clear.", 5)
    ],
    "test": [
        ("Assertions stand firm,", 5),
        ("Guarding against unseen storms,", 7),
        ("Confidence awakes.", 5)
    ],
    "default": [
        ("Keyboards click and clack,", 5),
        ("Logic weaves through silent night,", 7),
        ("Code becomes serene.", 5)
    ]
}

ALT_TEMPLATES = {
    "fix": [
        ("Shadows cleared away,", 5),
        ("The stack trace fades into dust,", 7),
        ("System breathes anew.", 5)
    ],
    "feat": [
        ("Seeds sown in the repo,", 5),
        ("Growing tall with every push,", 7),
        ("Wonder takes its form.", 5)
    ],
    "refactor": [
        ("Stripping old debris,", 5),
        ("Minimal lines stand tall now,", 7),
        ("Pure structure remains.", 5)
    ],
    "default": [
        ("Commits stream like rain,", 5),
        ("Washing over ancient code,", 7),
        ("Dawn breaks on the branch.", 5)
    ]
}

def count_syllables(word: str) -> int:
    """Approximate syllable count for a word."""
    word = word.lower()
    if len(word) <= 3:
        return 1
    word = re.sub(r'(?:[^laeiouy]|ed|es|e)$', '', word)
    word = re.sub(r'^y', '', word)
    syllables = len(re.findall(r'[aeiouy]{1,2}', word))
    return max(1, syllables)

def get_git_context() -> str:
    """Retrieve recent git commit messages or status."""
    try:
        result = subprocess.run(
            ["git", "log", "-n", "5", "--pretty=format:%s"],
            capture_output=True,
            text=True,
            check=True
        )
        logs = result.stdout.lower()
        if logs:
            return logs
    except (subprocess.SubprocessError, FileNotFoundError):
        pass
    return ""

def generate_haiku(custom_text: str = None) -> list:
    """Generate a 3-line haiku based on git activity or custom text."""
    text = custom_text or get_git_context()
    
    # Determine theme
    theme = "default"
    if any(k in text for k in ["fix", "bug", "patch", "error", "issue", "crash"]):
        theme = "fix"
    elif any(k in text for k in ["feat", "add", "new", "create", "implement"]):
        theme = "feat"
    elif any(k in text for k in ["refactor", "clean", "optimize", "perf", "style"]):
        theme = "refactor"
    elif any(k in text for k in ["doc", "readme", "comment"]):
        theme = "docs"
    elif any(k in text for k in ["test", "spec", "coverage"]):
        theme = "test"
        
    # Choose between main theme and alternative based on random or hash
    pool = THEMES.get(theme, THEMES["default"])
    if random.choice([True, False]) and theme in ALT_TEMPLATES:
        pool = ALT_TEMPLATES[theme]
        
    return [line[0] for line in pool]
