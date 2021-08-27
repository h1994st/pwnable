from pwn import *


def main():
    server = ssh(user="random", host="pwnable.kr", port=2222, password="guest")
    if not server.connected():
        return

    # with the default random seed, the first random value is always 1804289383
    payload = f"{1804289383 ^ 0xdeadbeef}".encode("ascii")
    print(payload)

    proc = server.process(executable="./random")
    proc.sendline(payload)
    lines = proc.recvall().strip().split(b"\n")
    flag = lines[-1]
    print(flag)

    server.close()


if __name__ == "__main__":
    main()
