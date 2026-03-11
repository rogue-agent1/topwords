#!/usr/bin/env python3
"""topwords - Extract top keywords and phrases from text.

Single-file, zero-dependency CLI.
"""

import sys
import argparse
import re
from collections import Counter

STOP = {"the","a","an","and","or","but","in","on","at","to","for","of","with","by","from",
        "is","it","its","was","are","be","been","being","have","has","had","do","does","did",
        "will","would","could","should","may","might","shall","can","this","that","these",
        "those","i","you","he","she","we","they","me","him","her","us","them","my","your",
        "his","our","their","not","no","so","if","as","up","out","about","into","over",
        "after","then","than","too","very","just","also","more","some","any","all","each",
        "which","when","where","how","what","who","there","here"}


def tokenize(text, min_len=2):
    words = re.findall(r'[a-zA-Z]+', text.lower())
    return [w for w in words if len(w) >= min_len and w not in STOP]


def cmd_words(args):
    text = open(args.file).read() if args.file else sys.stdin.read()
    words = tokenize(text, args.min_length)
    for word, count in Counter(words).most_common(args.top):
        bar = "█" * min(count, 25)
        print(f"  {count:5d}  {bar}  {word}")


def cmd_bigrams(args):
    text = open(args.file).read() if args.file else sys.stdin.read()
    words = tokenize(text, args.min_length)
    bigrams = [f"{words[i]} {words[i+1]}" for i in range(len(words)-1)]
    for phrase, count in Counter(bigrams).most_common(args.top):
        if count < 2: break
        print(f"  {count:5d}  {phrase}")


def cmd_compare(args):
    """Compare keywords between two files."""
    words1 = set(tokenize(open(args.file1).read()))
    words2 = set(tokenize(open(args.file2).read()))
    only1 = words1 - words2
    only2 = words2 - words1
    shared = words1 & words2
    print(f"  Only in {args.file1}: {len(only1)}")
    for w in sorted(only1)[:10]: print(f"    {w}")
    print(f"  Only in {args.file2}: {len(only2)}")
    for w in sorted(only2)[:10]: print(f"    {w}")
    print(f"  Shared: {len(shared)}")


def main():
    p = argparse.ArgumentParser(prog="topwords", description="Extract top keywords")
    sub = p.add_subparsers(dest="cmd")
    s = sub.add_parser("words", aliases=["w"], help="Top words"); s.add_argument("-f", "--file")
    s.add_argument("-n", "--top", type=int, default=20); s.add_argument("-m", "--min-length", type=int, default=3)
    s = sub.add_parser("bigrams", aliases=["b"], help="Top bigrams"); s.add_argument("-f", "--file")
    s.add_argument("-n", "--top", type=int, default=15); s.add_argument("-m", "--min-length", type=int, default=3)
    s = sub.add_parser("compare", aliases=["c"], help="Compare files"); s.add_argument("file1"); s.add_argument("file2")
    args = p.parse_args()
    if not args.cmd: p.print_help(); return 1
    cmds = {"words": cmd_words, "w": cmd_words, "bigrams": cmd_bigrams, "b": cmd_bigrams, "compare": cmd_compare, "c": cmd_compare}
    return cmds[args.cmd](args) or 0


if __name__ == "__main__":
    sys.exit(main())
