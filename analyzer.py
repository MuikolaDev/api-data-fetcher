class DataAnalyzer:
    def __init__(self, data: list):
        self.data = data

    def get_longest_items(self, top_n=3):
        """Returns the items with the longest 'body' text by character count."""
        # Filter items that actually have a body
        valid_items = [item for item in self.data if 'body' in item]
        sorted_items = sorted(valid_items, key=lambda x: len(x.get('body', '')), reverse=True)
        return sorted_items[:top_n]

    def get_average_word_count(self):
        """Calculates the average word count of the 'body' field across all items."""
        total_words = 0
        valid_items = 0
        
        for item in self.data:
            if 'body' in item:
                words = len(item['body'].split())
                total_words += words
                valid_items += 1
                
        if valid_items == 0:
            return 0.0
            
        return total_words / valid_items

    def get_user_aggregation(self):
        """Aggregates the number of items per 'userId' (if applicable)."""
        agg = {}
        for item in self.data:
            if 'userId' in item:
                uid = item['userId']
                agg[uid] = agg.get(uid, 0) + 1
        return agg
