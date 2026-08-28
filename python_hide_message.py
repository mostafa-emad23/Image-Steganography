# stegano.py
from PIL import Image
import sys

def _int_to_bits(n, bits):
    return [(n >> i) & 1 for i in range(bits)][::-1]

def _bytes_to_bits(data: bytes):
    for b in data:
        for i in range(8)[::-1]:
            yield (b >> i) & 1

def embed_message(input_path: str, output_path: str, message: str):
    img = Image.open(input_path)
    if img.mode not in ('RGB', 'RGBA'):
        img = img.convert('RGB')
    pixels = img.load()
    width, height = img.size

    data = message.encode('utf-8')
    msg_len = len(data)  # bytes
    # store length in 32 bits (can store up to ~4GB)
    len_bits = _int_to_bits(msg_len, 32)
    msg_bits = list(len_bits) + list(_bytes_to_bits(data))

    capacity = width * height * 3  # using R,G,B channels
    if len(msg_bits) > capacity:
        raise ValueError(f"Message too large for image capacity ({len(msg_bits)} > {capacity} bits).")

    bit_idx = 0
    for y in range(height):
        for x in range(width):
            if bit_idx >= len(msg_bits):
                break
            pix = list(pixels[x, y])
            # ensure we only work with RGB (ignore alpha channel if present)
            for channel in range(3):  # R,G,B
                if bit_idx >= len(msg_bits):
                    break
                pix[channel] = (pix[channel] & ~1) | msg_bits[bit_idx]
                bit_idx += 1
            pixels[x, y] = tuple(pix) if img.mode == 'RGB' else tuple(pix) + (pixels[x, y][3],)
        if bit_idx >= len(msg_bits):
            break

    img.save(output_path, 'PNG')
    print(f"Embedded {msg_len} bytes into '{output_path}' (used {len(msg_bits)} bits).")

def extract_message(stego_path: str) -> str:
    img = Image.open(stego_path)
    if img.mode not in ('RGB', 'RGBA'):
        img = img.convert('RGB')
    pixels = img.load()
    width, height = img.size

    bits = []
    # first read 32 bits for length
    needed = 32
    bit_idx = 0
    for y in range(height):
        for x in range(width):
            pix = pixels[x, y]
            for channel in range(3):
                bits.append(pix[channel] & 1)
                bit_idx += 1
                if bit_idx == needed:
                    break
            if bit_idx == needed:
                break
        if bit_idx == needed:
            break

    # convert first 32 bits to length (bytes)
    length = 0
    for b in bits:
        length = (length << 1) | b

    total_bits = 32 + length * 8
    if total_bits > width * height * 3:
        raise ValueError("Declared message length exceeds image capacity or image corrupted.")

    # read remaining bits
    bits = []
    bit_idx = 0
    for y in range(height):
        for x in range(width):
            pix = pixels[x, y]
            for channel in range(3):
                # skip first 32 bits positions
                pos = y * width * 3 + x * 3 + channel
                if pos < 32:
                    continue
                bits.append(pix[channel] & 1)
                bit_idx += 1
                if bit_idx >= length * 8:
                    break
            if bit_idx >= length * 8:
                break
        if bit_idx >= length * 8:
            break

    # group into bytes
    b_array = bytearray()
    for i in range(0, len(bits), 8):
        byte = 0
        for j in range(8):
            byte = (byte << 1) | bits[i + j]
        b_array.append(byte)

    return b_array.decode('utf-8', errors='replace')

if __name__ == "__main__":
    # usage:
    # embed: python stegano.py embed input.png output.png "secret message"
    # extract: python stegano.py extract output.png
    if len(sys.argv) < 3:
        print("Usage:\n embed: python stegano.py embed input.png output.png \"message\"\n extract: python stegano.py extract stego.png")
        sys.exit(1)

    cmd = sys.argv[1].lower()
    if cmd == 'embed':
        _, _, inp, outp, msg = sys.argv[0], sys.argv[1], sys.argv[2], sys.argv[3], " ".join(sys.argv[4:])
        # above is clumsy to allow spaces in message; simpler:
        inp = sys.argv[2]; outp = sys.argv[3]; msg = " ".join(sys.argv[4:])
        embed_message(inp, outp, msg)
    elif cmd == 'extract':
        path = sys.argv[2]
        message = extract_message(path)
        print("Extracted message:")
        print(message)
    else:
        print("Unknown command. Use 'embed' or 'extract'.")
