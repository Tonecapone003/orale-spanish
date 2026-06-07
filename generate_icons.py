import base64, struct, zlib, os

def make_png(size, bg, text_lines):
    """Generate a simple PNG icon with colored background and emoji-style text."""
    w = h = size
    # Create pixel data
    pixels = []
    for y in range(h):
        row = []
        for x in range(w):
            # Border
            if x < 4 or x >= w-4 or y < 4 or y >= h-4:
                row.extend([26, 16, 8, 255])  # dark border
            # Flag stripes at top
            elif y < size//8:
                stripe = x // (w//3)
                if stripe == 0: row.extend([0, 177, 64, 255])    # verde
                elif stripe == 1: row.extend([245, 240, 232, 255]) # blanco
                else: row.extend([206, 17, 38, 255])              # rojo
            # Flag stripes at bottom
            elif y >= size - size//8:
                stripe = x // (w//3)
                if stripe == 0: row.extend([0, 177, 64, 255])
                elif stripe == 1: row.extend([245, 240, 232, 255])
                else: row.extend([206, 17, 38, 255])
            else:
                row.extend(bg)
        pixels.append(row)

    # Draw simple star/sun in center (Mexican eagle nod)
    cx, cy = w//2, h//2
    r = size // 6
    for y in range(h):
        for x in range(w):
            dx, dy = x-cx, y-cy
            dist = (dx*dx + dy*dy)**0.5
            if dist < r:
                # Gold circle
                pixels[y][x*4:x*4+4] = [244, 163, 0, 255]
            elif dist < r*1.15:
                # Dark ring
                pixels[y][x*4:x*4+4] = [26, 16, 8, 255]

    # Convert to PNG
    def make_chunk(name, data):
        c = struct.pack('>I', len(data)) + name + data
        return c + struct.pack('>I', zlib.crc32(name + data) & 0xffffffff)

    raw = b''
    for row in pixels:
        raw += b'\x00' + bytes(row)

    png = b'\x89PNG\r\n\x1a\n'
    png += make_chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0))
    # RGBA = color type 6
    png = b'\x89PNG\r\n\x1a\n'
    
    ihdr = struct.pack('>II', w, h) + bytes([8, 6, 0, 0, 0])
    png += make_chunk(b'IHDR', ihdr)
    
    compressed = zlib.compress(raw, 9)
    png += make_chunk(b'IDAT', compressed)
    png += make_chunk(b'IEND', b'')
    return png

bg_dark = [26, 16, 8, 255]
for size in [192, 512]:
    png_data = make_png(size, bg_dark, [])
    with open(f'/home/claude/orale-pwa/icons/icon-{size}.png', 'wb') as f:
        f.write(png_data)
    print(f"Generated icon-{size}.png ({len(png_data)} bytes)")
