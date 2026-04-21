class Color:
    # Strict Aesthetic Constraint: Emerald, Amber, Red
    EMERALD = '\033[92m'
    AMBER = '\033[93m'
    RED = '\033[91m'
    RESET = '\033[0m'

def log_info(msg: str):
    print(f"{Color.EMERALD}[INFO]{Color.RESET} {msg}")

def log_warn(msg: str):
    print(f"{Color.AMBER}[WARN]{Color.RESET} {msg}")

def log_error(msg: str):
    print(f"{Color.RED}[ERROR]{Color.RESET} {msg}")

def print_report(resource: str, count: int, top_longest: list, avg_words: float, user_agg: dict = None):
    print("\n" + "="*50)
    print(f"{Color.EMERALD}🔁 API DATA ANALYSIS REPORT{Color.RESET}")
    print("="*50)
    print(f"Resource Analyzed: {Color.AMBER}{resource.upper()}{Color.RESET}")
    print(f"Total Items Fetched: {count}")
    print(f"Average Word Count (body): {avg_words:.2f} words")
    print("-" * 50)
    print(f"{Color.AMBER}Top 3 Longest Items (by characters):{Color.RESET}")
    for idx, item in enumerate(top_longest, 1):
        # Truncate body for display
        body_snippet = item.get('body', '').replace('\n', ' ')[:40] + "..."
        print(f"  {idx}. ID: {item.get('id')} | Length: {len(item.get('body', ''))} chars | Snippet: {body_snippet}")
    
    if user_agg:
        print("-" * 50)
        print(f"{Color.AMBER}Top 3 Most Active Users:{Color.RESET}")
        # Sort users by post count
        sorted_users = sorted(user_agg.items(), key=lambda x: x[1], reverse=True)[:3]
        for user_id, post_count in sorted_users:
            print(f"  User ID: {user_id} | Posts: {post_count}")
            
    print("="*50 + "\n")
