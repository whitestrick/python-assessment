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


def identify_most_common_word(text):
    """Return the word that appears most often in the text, or None if there are no words."""
    words = re.findall(r"\b\w+\b", text.lower())

    # An empty string has no words, so there is no most common word
    if len(words) == 0:
        return None

    # Build a dictionary like {"the": 40, "apple": 12, ...}
    word_counts = {}
    for word in words:
        if word in word_counts:
            word_counts[word] += 1
        else:
            word_counts[word] = 1

    # Find the word with the highest count
    most_common_word = None
    highest_count = 0
    for word, count in word_counts.items():
        # ">" (not ">=") means that on a tie the word seen first wins
        if count > highest_count:
            highest_count = count
            most_common_word = word

    return most_common_word


def calculate_average_word_length(text):
    """Return the average length of the words in the text as a float."""
    # Punctuation is not matched by \w, so it never counts toward word length
    words = re.findall(r"\b\w+\b", text)

    # No words (empty text or only punctuation) means an average of 0
    if len(words) == 0:
        return 0.0

    # Add up the length of every word
    total_letters = 0
    for word in words:
        total_letters += len(word)

    # Dividing with / always gives a float in Python
    return total_letters / len(words)


def count_paragraphs(text):
    """Return the number of paragraphs, where paragraphs are separated by blank lines."""
    # A blank line is a newline, optional spaces, then another newline
    # strip() removes blank lines at the very start and end of the text
    blocks = re.split(r"\n\s*\n", text.strip())

    # Count only the blocks that contain real text
    paragraph_count = 0
    for block in blocks:
        if block.strip() != "":
            paragraph_count += 1

    # The lab says an empty string counts as 1 paragraph
    if paragraph_count == 0:
        return 1
    return paragraph_count


def count_sentences(text):
    """Return the number of sentences, ending with a period, ! or ?."""
    # Cut the text at every run of . ! or ? (so "..." or "?!" is one cut)
    pieces = re.split(r"[.!?]+", text)

    # Count only the pieces that contain a letter or digit.
    # This skips empty leftovers such as the closing quote ” after the last period.
    sentence_count = 0
    for piece in pieces:
        if re.search(r"\w", piece):
            sentence_count += 1

    # The lab says an empty string counts as 1 sentence
    if sentence_count == 0:
        return 1
    return sentence_count


def ask_for_word():
    """Ask the user for a word and keep asking until they type something."""
    word = ""
    # The while loop repeats as long as the word is still empty
    while word == "":
        word = input("Enter the word you want to count: ").strip()
        if word == "":
            print("You did not type anything. Please try again.")
    return word


def main():
    """Run the program: read the article, ask for a word, and show every result."""
    article = read_article(ARTICLE_FILE)

    # If the file was missing or empty there is nothing to analyze
    if article == "":
        print("Nothing to analyze. Please check that the article file exists.")
        return

    print("News Article Analysis")
    print("---------------------")

    # 1. Count a specific word chosen by the user
    search_word = ask_for_word()
    word_count = count_specific_word(article, search_word)
    print(f"The word '{search_word}' appears {word_count} time(s).")

    # 2. Most common word
    most_common_word = identify_most_common_word(article)
    print(f"Most common word: {most_common_word}")

    # 3. Average word length, rounded to 2 decimal places for display
    average_length = calculate_average_word_length(article)
    print(f"Average word length: {average_length:.2f} characters")

    # 4. Number of paragraphs
    paragraph_count = count_paragraphs(article)
    print(f"Number of paragraphs: {paragraph_count}")

    # 5. Number of sentences
    sentence_count = count_sentences(article)
    print(f"Number of sentences: {sentence_count}")


# Only run main() when this file is run directly, not when it is imported
if __name__ == "__main__":
    main()
