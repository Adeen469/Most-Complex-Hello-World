.model small
.stack 100h
.data
    msg db 72, 101, 108, 108, 111, 32, 87, 111, 114, 108, 100, 36
.code
main proc
    mov ax, @data
    mov ds, ax
    lea dx, msg
    mov ah, 09h
    int 21h
    mov ah, 4ch
    int 21h
main endp
end main
