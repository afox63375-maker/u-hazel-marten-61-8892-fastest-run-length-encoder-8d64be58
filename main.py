"""Run-length encoder: one line of lowercase letters in, letter+count pairs out.

Reads the single ``<id>.in`` file from MAKEFUN_INPUT_DIR (fallback /input)
and writes ``<id>.out`` into MAKEFUN_OUTPUT_DIR (fallback /output).
"""

import os

# PAIR[c][n] is the two output bytes for a run of letter c with length n,
# for the single-digit lengths that dominate the test data.  Rows for the
# line-end bytes hold empty pairs, so a trailing LF / CRLF flushes the last
# real run and then contributes nothing itself.
PAIR = [None] * 128
SINGLE = [None] * 128
for _c in range(97, 123):
    PAIR[_c] = tuple(bytes((_c, 48 + _n)) for _n in range(10))
    SINGLE[_c] = bytes((_c,))
PAIR[10] = PAIR[13] = (b"",) * 10


def encode_plain(data):
    """Byte-at-a-time scan; best when runs are short."""
    parts = []
    append = parts.append
    pair = PAIR
    prev = data[0]
    row = pair[prev]
    run = 0
    for ch in data:
        if ch == prev:
            run += 1
        else:
            try:
                append(row[run])
            except IndexError:
                append(SINGLE[prev] + str(run).encode())
            prev = ch
            row = pair[ch]
            run = 1
    if prev > 96:
        try:
            append(row[run])
        except IndexError:
            append(SINGLE[prev] + str(run).encode())
    return b"".join(parts)


def encode_blocked(data):
    """Same scan, but uniform 512-byte blocks are counted in C via count().

    Worth it only when the line holds long runs, so main() probes for one
    before choosing this path; on short-run lines the block checks would
    cost more than they save.
    """
    parts = []
    append = parts.append
    pair = PAIR
    prev = data[0]
    row = pair[prev]
    run = 0
    size = len(data)
    for start in range(0, size, 512):
        stop = start + 512
        if stop > size:
            stop = size
        head = data[start]
        if data.count(head, start, stop) == stop - start:
            if head == prev:
                run += stop - start
            else:
                try:
                    append(row[run])
                except IndexError:
                    append(SINGLE[prev] + str(run).encode())
                prev = head
                row = pair[head]
                run = stop - start
        else:
            for ch in data[start:stop]:
                if ch == prev:
                    run += 1
                else:
                    try:
                        append(row[run])
                    except IndexError:
                        append(SINGLE[prev] + str(run).encode())
                    prev = ch
                    row = pair[ch]
                    run = 1
    if prev > 96:
        try:
            append(row[run])
        except IndexError:
            append(SINGLE[prev] + str(run).encode())
    return b"".join(parts)


def has_long_run(data):
    """Probe 16 spread-out spots for a run of at least 128 same letters."""
    size = len(data)
    if size <= 8192:
        return False
    step = size // 16
    for start in range(0, size, step):
        head = data[start]
        if head > 96 and data.count(head, start, start + 128) == 128:
            return True
    return False


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as handle:
        data = handle.read()
    answer = encode_blocked(data) if has_long_run(data) else encode_plain(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as handle:
        handle.write(answer)


main()
