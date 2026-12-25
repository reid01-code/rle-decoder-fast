import os
import sys


def decode(data: bytes) -> bytes:
    # Strip exactly the trailing LF (and a CR before it, if present).
    if data.endswith(b"\n"):
        data = data[:-1]
        if data.endswith(b"\r"):
            data = data[:-1]
    if not data:
        return b"\n"
    out = bytearray()
    append = out.extend
    # Cache single-letter bytes so each pair reuses one object.
    singles = [bytes((value,)) for value in range(128)]
    letter = 0
    count = 0
    have_letter = False
    for byte in data:
        if 48 <= byte <= 57:  # digit: accumulate the run count
            count = count * 10 + (byte - 48)
        else:  # a lowercase letter starts a new pair
            if have_letter:
                append(singles[letter] * count)
            letter = byte
            count = 0
            have_letter = True
    if have_letter:
        append(singles[letter] * count)
    out.append(10)
    return bytes(out)


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    try:
        for entry in os.listdir(input_dir):
            if entry.endswith(".in"):
                name = entry
                break
    except OSError:
        name = None
    if name is None:
        sys.stdout.buffer.write(decode(sys.stdin.buffer.read()))
        return
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, name[:-3] + ".out"), "wb") as handle:
        handle.write(decode(data))


if __name__ == "__main__":
    main()
