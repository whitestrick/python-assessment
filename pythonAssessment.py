"""
pythonAssessment.py
Text analysis tool for a news article.
"""

# Name of the text file that holds the article
ARTICLE_FILE = "news_article.txt"


def read_article(filename):
    """Read the whole article file into one string and return it."""
    # try/except stops the program from crashing if the file is missing
    try:
        # encoding="utf-8" keeps curly quotes like “ ” readable
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"Could not find the file '{filename}'.")
        return ""


def main():
    """Run the program."""
    article = read_article(ARTICLE_FILE)
    print(f"Article loaded: {len(article)} characters")


# Only run main() when this file is run directly, not when it is imported
if __name__ == "__main__":
    main()
