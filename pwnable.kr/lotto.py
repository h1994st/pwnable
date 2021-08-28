from pwn import *


def main():
    server = ssh(user="lotto", host="pwnable.kr", port=2222, password="guest")
    if not server.connected():
        return

    proc = server.process(executable="./lotto")

    while True:
        proc.sendline(b"1")
        proc.recvuntil(b"Submit your 6 lotto bytes : ")
        proc.sendline(b"######")
        lines = proc.recvlines(2)
        if b"bad" not in lines[-1]:
            # Correct
            print(lines[-1])
            break

    server.close()


if __name__ == "__main__":
    main()
