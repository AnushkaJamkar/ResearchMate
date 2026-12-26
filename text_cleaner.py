def clean_text(text):
    words = text.split()
    cleaned_text = " ".join(words)

    return cleaned_text


if __name__ == "__main__":
    sample = "Artificial    Intelligence\n\nis   amazing."

    print("Original:", sample)
    print("Cleaned:", clean_text(sample))