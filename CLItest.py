import argparse
import re
from collections import Counter
def extract_words(filename):
    """Returns a list of lowercase words extracted from a file"""
    with open(filename, "r") as f:
        text = f.read().lower()
        words = re.findall(r"\b\w+\b", text)
    return words
def count_words(words, min_length, top):
    """Filter words and return (word, count) tuples"""
    filtered = [w for w in list if len(w) >= min_length]
    counts = Counter(filtered)
    return counts.most_common(top) if top else counts.most_common()
def format_output(words):
    """Format (word, count) pairs into strings"""
    return [f"{word}: {count}" for word, count in list]
def write_output(words, filename=None):
    """Print to stdout or write to file"""
    if filename is None:
        print("\n".join(words))
    else:
        with open(filename, "w") as f:
            f.write("\n".join(words))                
def main():
    parser = argparse.ArgumentParser()
    
    parser.add_argument("filename")
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--min_length", type=int, default=1)
    parser.add_argument("--output", type=str)
    parser.add_argument("--verbose", action="store_true")

    args = parser.parse_args()

    text = open(args.filename).read().lower()
    words = re.findall(r"\b\w+\b", text) # encuentra todas las palabras completas, devuelve una lista de strings de ellas
    filtered = [w for w in words if len(w) >= args.min_length]
    counts = Counter(filtered) # generar un counter de las palabras de word (diccionario con key=palabra value=ocurrencias)
    top_words = counts.most_common(args.top)
    output_lines = [f"{word}: {count}" for word, count in top_words]
    
    if args.output:
        with open(args.output, "w") as f:
            f.write("\n".join(output_lines))
    else:
        print("\n".join(output_lines))


if __name__ == "__main__":
    main()


