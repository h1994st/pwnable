from pwn import *


def main():
    server = remote("pwnable.kr", 9007)
    if not server.connected():
        return

    num_wins = 0
    while num_wins < 100:
        line = server.recvline_startswith(b"N=")
        num_strs = line.strip().split(b" ")
        N = int(num_strs[0][2:])
        C = int(num_strs[1][2:])
        l = 0
        r = N
        m = (l + r) // 2
        for _ in range(C):
            payload = [str(i) for i in range(l, m)]
            payload = " ".join(payload)
            payload = payload.encode("ascii")
            server.sendline(payload)
            line = server.recvline(keepends=False)
            weight = int(line)
            if weight != 10 * (m - l):
                r = m
            else:
                l = m
            m = (l + r) // 2

        # Send the answer
        payload = str(m)
        payload = payload.encode("ascii")
        server.sendline(payload)

        # Result
        line = server.recvline(keepends=False)
        line = line.decode("ascii")
        if not line.startswith("Correct!"):
            # Wrong
            print(line)
            server.close()
            return

        num_wins += 1
        print(num_wins)

    # server.interactive()
    lines = server.recvall().strip().split(b"\n")
    flag = lines[-2]
    print(flag)

    server.close()


if __name__ == "__main__":
    main()
