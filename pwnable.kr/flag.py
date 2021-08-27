from pwn import *
from sh import rm, upx, wget


def clean_files():
    rm("-f", "flag", "flag_unpacked")


def main():
    """
    Download: http://pwnable.kr/bin/flag
    """

    # Download the binary file
    wget("http://pwnable.kr/bin/flag")

    # Unpack the binary
    upx("-d", "flag", "-o", "flag_unpacked")

    elf = ELF("./flag_unpacked")
    # 0x006c2070, <flag>
    flag_addr = elf.u32(0x006c2070)
    if flag_addr != 0x00496628:
        print("Incorrect address!")
        return

    flag = elf.string(flag_addr)
    print(flag)


if __name__ == "__main__":
    clean_files()
    main()
    clean_files()
