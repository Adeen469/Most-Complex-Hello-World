def generate(text):
    lines = [
        ".model small",
        ".stack 100h",
        ".data",
        "    msg db " + ", ".join(str(ord(ch)) for ch in text) + ", 36",
        ".code",
        "main proc",
        "    mov ax, @data",
        "    mov ds, ax",
        "    lea dx, msg",
        "    mov ah, 09h",
        "    int 21h",
        "    mov ah, 4ch",
        "    int 21h",
        "main endp",
        "end main",
    ]
    return "\n".join(lines) + "\n"
