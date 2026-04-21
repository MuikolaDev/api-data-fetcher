import argparse
import sys
from fetcher import DataFetcher
from analyzer import DataAnalyzer
from utils import log_error, print_report

def main():
    parser = argparse.ArgumentParser(description="🔁 API Data Fetcher & Analyzer")
    parser.add_argument("--resource", type=str, default="posts", choices=["posts", "comments", "todos"], 
                        help="The JSONPlaceholder resource to fetch (default: posts)")
    parser.add_argument("--limit", type=int, default=100, help="Limit the number of items to fetch")
    
    args = parser.parse_args()

    # 1. Fetch
    fetcher = DataFetcher()
    data = fetcher.fetch(args.resource, args.limit)

    if not data:
        log_error("Failed to retrieve data. Exiting.")
        sys.exit(1)

    # 2. Analyze
    analyzer = DataAnalyzer(data)
    top_longest = analyzer.get_longest_items(top_n=3)
    avg_words = analyzer.get_average_word_count()
    
    user_agg = None
    if args.resource in ["posts", "todos"]:
        user_agg = analyzer.get_user_aggregation()

    # 3. Report
    print_report(
        resource=args.resource,
        count=len(data),
        top_longest=top_longest,
        avg_words=avg_words,
        user_agg=user_agg
    )

if __name__ == "__main__":
    main()
