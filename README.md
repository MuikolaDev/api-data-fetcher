# 🔁 API Data Fetcher & Analyzer

A Python tool that interacts with a public REST API (`JSONPlaceholder`) to fetch mock data, process the JSON payloads, and output aggregated statistical reports to the terminal.

## 🚀 Features

- **Network Resilience**: Uses the `requests` library with built-in timeouts and error handling (`raise_for_status()`) to gracefully manage network failures.
- **Data Aggregation**: Analyzes fetched payloads to compute:
  - Average word counts across entries.
  - The top N longest posts by character count.
  - User activity aggregation (grouping posts by `userId`).
- **Dynamic Routing**: Uses CLI arguments to switch between different API resources (e.g., `posts`, `comments`, `todos`).

## 🎨 Aesthetics

Terminal output strictly adheres to a custom ANSI color palette: **Emerald Green** for headers and success messages, **Amber/Yellow** for warnings and highlights, and **Red** for errors. Default blues and purples are explicitly avoided.

## 📦 Installation & Setup

1. Navigate to the project directory:
   ```bash
   cd /Users/muideenkola/Projects/api-data-fetcher
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 🎮 Usage

Run the CLI tool and specify the resource and limit:

```bash
# Fetch and analyze 100 posts
python3 cli.py --resource posts --limit 100

# Fetch and analyze 50 comments
python3 cli.py --resource comments --limit 50
```

## 📂 Architecture

- `fetcher.py`: Manages the HTTP Session, endpoints, and error handling.
- `analyzer.py`: Contains the logic for parsing and aggregating the JSON data.
- `cli.py`: Orchestrates the fetcher and analyzer based on user arguments.
- `utils.py`: Provides strict, color-coded logging and reporting functions.
