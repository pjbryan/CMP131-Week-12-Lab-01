# PJ Bryan
# CMP-131-80230
# Week 12
# Lab 01
# String Manipulation
# 12/11/2026

# Main Function
def main():
    # Program title
    print("STRING MANIPULATION PROGRAM")
    print()

    # Store user input
    text = input("Enter a sentence or phrase: ")

    # Input validation, keep asking until the entry is not empty
    while text.strip() == "":
        print("Error: You must enter some text.")
        text = input("Enter a sentence or phrase: ")

    # Remove unnecessary spaces from the beginning and end
    cleanText = text.strip()
    print()
    print('Original string: "' + text + '"')
    print('Stripped string: "' + cleanText + '"')

    # Character indexing
    print()
    print("STRING INFORMATION")
    print("First character:", cleanText[0])
    print("Last character:", cleanText[-1])

    # String length
    print("Number of characters:", len(cleanText))

    # String slicing
    print()
    print("STRING SLICES")
    print("First five characters:", cleanText[:5])
    print("Last five characters:", cleanText[-5:])
    print("Characters from index 2 through 6:", cleanText[2:7])

    # Letter formatting
    print()
    print("LETTER CASE")
    print("Uppercase:", cleanText.upper())
    print("Lowercase:", cleanText.lower())

    # Text replacement
    print()
    oldWord = input("Enter the text you want to replace: ")
    newWord = input("Enter the replacement text: ")
    newText = cleanText.replace(oldWord, newWord)

    print()
    print("Original string:", cleanText)
    print("Modified string:", newText)
    if newText == cleanText:
        print("No matching text was found.")

    # Splitting the string into words
    words = cleanText.split()
    print()
    print("WORDS")
    print(words)
    print("Number of words:", len(words))

    # Display each word with a number
    print()
    print("INDIVIDUAL WORDS")
    number = 1
    for word in words:
        print("Word", str(number) + ":", word)
        number = number + 1

    # Final output
    print()
    print("String manipulation completed successfully.")


# Start the program
main()