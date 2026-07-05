# 📰 news-reader

A dead-simple CLI tool to read the latest news headlines — right from your terminal.

```
  📰  Hacker News — Top Stories
  ──────────────────────────────────────────────────

   1. Show HN: A new open-source tool for developers
      ⬆ 342 points  ·  by jhacker
      🔗  https://example.com

   2. Why Rust is eating the world
      ⬆ 289 points  ·  by ferris
      🔗  https://example.com/rust
```

## ✨ Features

- 🚀 **Zero dependencies** — uses only Python stdlib
- 📡 **Multiple sources** — Hacker News, NYTimes RSS (more coming!)
- 🎨 **Pretty terminal output** with emoji
- 📋 **JSON output** for piping to other tools
- ⚡ **Fast** — fetches only what you need

## 📦 Installation

```bash
# Clone the repo
git clone https://github.com/yzbywyy/news-reader.git
cd news-reader

# Make it executable
chmod +x news_reader.py

# (Optional) Add to PATH
sudo ln -s $(pwd)/news_reader.py /usr/local/bin/news-reader
```

## 🚀 Usage

```bash
# Top 10 Hacker News stories (default)
./news_reader.py

# Top 5 only
./news_reader.py -n 5

# NYTimes headlines (via RSS)
./news_reader.py -s nytimes

# JSON output (pipe to jq)
./news_reader.py -j | jq '.[0].title'
```

### Options

| Flag | Description |
|------|-------------|
| `-n, --count N` | Number of headlines (default: 10, max: 50) |
| `-s, --source SRC` | News source: `hackernews` or `nytimes` |
| `-j, --json` | Output as JSON |
| `-h, --help` | Show help |

## 🔧 Development

```bash
python3 news_reader.py -s hackernews -n 5
python3 news_reader.py -s nytimes -j | python3 -m json.tool
```

## 📝 License

MIT
