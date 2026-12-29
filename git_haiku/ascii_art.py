"""
ASCII art banners and styling for git-haiku.
"""

BANNER = r"""
   ____ _ _     _   _       _ _          
  / ___(_) |_  | | | | __ _(_| | ___   _ 
 | |  _| | __| | |_| |/ _` | | |/ / | | |
 | |_| | | |_  |  _  | (_| | |   <| |_| |
  \____|_|\__| |_| |_|\__,_|_|_|\_\\__,_|
                                         
"""

def print_banner_haiku(haiku_lines: list, repo_name: str = "repository"):
    """Print the ASCII art banner and the haiku in a beautiful boxed format."""
    print(BANNER)
    print(f"  ✨ Poetic reflection for your recent git activity in [{repo_name}] ✨\n")
    print("  " + "═" * 44)
    for line in haiku_lines:
        print(f"    • {line}")
    print("  " + "═" * 44)
    print("\n  (5-7-5 syllables of pure Git Zen)\n")
