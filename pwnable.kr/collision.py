from pwn import *


def main():
    server = ssh(user="col", host="pwnable.kr", port=2222, password="guest")
    if not server.connected():
        return
    hashcode = 0x21DD09EC
    # cannot embed \x00 in the input string
    input_str = b"\xFF" * 16
    # add 4 here to make the sum of the first four 4-byte integers become zero
    input_str += (hashcode + 4).to_bytes(4, "little", signed=True)
    proc = server.process(argv=["./col", input_str], executable="./col")
    lines = proc.recvall().decode("utf-8").strip().split("\n")
    flag = lines[-1]
    print(flag)

    server.close()


if __name__ == "__main__":
    main()
