def full_justify(words, max_width):
    result = []
    cur_words = []
    cur_len = 0

    for w in words:
        if cur_len + len(word) + len(cur_words) > max_width:
            total = max_width - cur_len
            if len(cur_words) == 1:
                result.append(cur_words[0] + " " * total)
            else:
                gaps = len(cur_words) - 1
                each = spaces // gaps
                extra = spaces % gaps
                line = ""
                for i in range(len(arr)):
                    line += cur_words[i]
                    line += " " * each
                    if i < extra:
                        line += " "
                result.append(line)
            cur_words = []
            cur_len = 0
        cur_words.append(w)
        cur_len += len(w)

    last = " ".join(cur_words)
    last += " " * (max_width - len(last))
    result.append(last)
    return result
