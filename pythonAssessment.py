"""
pythonAssessment.py
Text analysis tool for a news article.
"""

# re is Python's regular expression module, used to find words
import re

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


def count_specific_word(text, word):
    """Count how many times a word appears in the text (whole words, ignoring case)."""
    # Lowercase both sides so "Master" and "master" are counted together
    search_word = word.lower().strip()

    # \b\w+\b finds whole words and leaves out punctuation like , . " “ ”
    words = re.findall(r"\b\w+\b", text.lower())

    count = 0
    for current_word in words:
        if current_word == search_word:
            count += 1

    # If there were no matches, count is still 0
    return count


def main():
    """Run the program."""
    article = read_article(ARTICLE_FILE)
    print(f"Article loaded: {len(article)} characters")


# Only run main() when this file is run directly, not when it is imported
if __name__ == "__main__":
    main()
