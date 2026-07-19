TEXT_COLUMN_ALIASES = (
    "tweet_text",
    "full_text",
    "review_text",
    "review",
    "reviews",
    "text",
    "content",
    "comment",
    "message",
)


def find_text_column(columns):
    """Select a likely text column while preserving its original label."""
    column_list = list(columns)
    normalized_columns = {
        str(column).strip().lower(): column
        for column in column_list
    }
    for alias in TEXT_COLUMN_ALIASES:
        if alias in normalized_columns:
            return normalized_columns[alias]
    return column_list[0] if column_list else None
