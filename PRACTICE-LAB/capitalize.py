def solve(s):
    chars = s.split(" ")
    word_lists = []

    for i in range(len(chars)):
        word_lists.append([])
        word = chars[i]

        if len(word) > 0:
            word_lists[i].append(word[0].upper())
            for ch in word[1:]:
                word_lists[i].append(ch)

    rebuilt_words = ["".join(chars) for chars in word_lists]
    return " ".join(rebuilt_words)


if __name__ == "__main__":
    s = input("Enter Your Name In Small Letters: ")
    print(solve(s))
