# 🌿 git-haiku

> Transform your git commits and code changes into poetic Zen haikus. Because every bug fix deserves 5-7-5 syllables.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%25+-blue.svg)](https://www.python.org/downloads/)

`git-haiku` is a lightweight, delightful CLI tool that inspects your recent git commit history or custom messages and distills your development sessions into serene 3-line Zen haikus.

---

## ✨ Features

- **🧠 Smart Git Analysis**: Detects themes in your commits (`fix`, `feat`, `refactor`, `docs`, `test`) to generate context-aware haikus.
- **🎨 Terminal ASCII Art**: Renders beautiful terminal banners and boxed haikus.
- **🔌 JSON Output**: Easily integrate into CI/CD pipelines, shell prompt scripts, or GitHub Actions.
- **⚡ Zero Heavy Dependencies**: Pure Python standard library implementation.

---

## 🚀 Installation

Clone the repository and install locally:

```bash
git clone https://github.com/yourusername/git-haiku.git
cd git-haiku
pip install -e .
```

---

## 📖 Usage

Run inside any Git repository to generate a haiku based on your recent commits:

```bash
git-haiku
```

### Options

- Provide custom text:
  ```bash
  git-haiku --text "fixed critical memory leak in database pool"
  ```
- Output as JSON:
  ```bash
  git-haiku --json
  ```

---

## 🛠️ Example Output

```text
   ____ _ _     _   _       _ _          
  / ___(_) |_  | | | | __ _(_| | ___   _ 
 | |  _| | __| | |_| |/ _` | | |/ / | | |
 | |_| | | |_  |  _  | (_| | |   <| |_| |
  \____|_|\__| |_| |_|\__,_|_|_|\_\\__,_|
                                         

  ✨ Poetic reflection for your recent git activity in [git-haiku] ✨

  ════════════════════════════════════════════
    • Silent bugs depart,
    • Tests turn green in morning light,
    • Peace returns to main.
  ════════════════════════════════════════════

  (5-7-5 syllables of pure Git Zen)
```

---

## 🧪 Running Tests

```bash
python3 -m unittest discover tests
```

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
