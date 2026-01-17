FROM mcr.microsoft.com/devcontainers/python:2-3.14-trixie

RUN dpkg --add-architecture i386 && \
    apt update && \
    apt install -y \
        build-essential \
        gdb \
        cmake \
        libc6:i386 \
        libstdc++6:i386 \
        netcat-openbsd && \
    curl -qsL 'https://install.pwndbg.re' | sh -s -- -t pwndbg-gdb
