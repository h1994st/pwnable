# 3x17

## Description

`nc chall.pwnable.tw 10105`

[3x17](https://pwnable.tw/static/chall/3x17)

## Summary

Static, no-PIE x86-64 binary (partial RELRO). `main` gives a single
arbitrary write of up to `0x18` bytes, then the program exits. The trick is to
reuse that one write via `.fini_array` to plant a ROP chain and pivot into it.
No leak is needed — every address is fixed.

## The bug

`main` reads an address and `0x18` bytes of data, then writes the data there
(roughly `read(0, atol(addr), 0x18)`). A 1-byte counter at `0x4B9330` gates the
body: it runs **only when the counter == 1**, so you nominally get exactly one
write.

## One write becomes many: the byte counter

Overwrite `.fini_array` (at `0x4B40F0`) with `[__libc_csu_fini, main]`:

```python
write(0x4B40F0, p64(0x402960) + p64(0x401B6D))  # [csu_fini, main]
```

On exit, `__libc_csu_fini` walks the 2-entry array backwards, calling `main`
(counter++) then calling itself — an infinite loop. But the counter is a
**byte**: after 256 calls it wraps `255 → 0 → 1`, so `main`'s body runs again
and hands you the next write. Each extra write is 256 loop iterations apart.

## Memory layout

The chain is laid in `.fini_array` and the writable `.data.rel.ro` page right
after it:

| offset | contents | role |
|--|--|--|
| `+0x00` | `csu_fini` → `leave;ret` | slot 0: keeps the loop alive, then the pivot (written **last**) |
| `+0x08` | `main` | slot 1: loop engine + bounce |
| `+0x10` | `pop rax; ret`, `0x3b` | execve syscall number |
| `+0x20` | `pop rdi; ret`, `0x4B4148` | `&"/bin/sh"` |
| `+0x30` | `pop rsi; ret`, `0` | argv = NULL |
| `+0x40` | `pop rdx; ret`, `0` | envp = NULL |
| `+0x50` | `syscall`, `"/bin/sh\0"` | the call + the string |

Slot 0 stays `csu_fini` until the whole chain is planted; the final write swaps
it to `leave;ret` to fire the pivot.

## The pivot

`__libc_csu_fini` keeps `rbp = 0x4B40F0` (the `.fini_array` base) across its
`call [rbp+rbx*8]` loop. When it calls slot 0 = `leave;ret`:

1. `leave;ret`: `rsp = rbp = 0x4B40F0`, then `ret` jumps to slot 1 = `main`
   (`rsp` now `0x4B4100`).
2. `main` is re-entered with the counter ≠ 1, so it **skips its body** and
   runs its own `leave;ret` epilogue, which lands `rsp` on slot 2.
3. The ROP chain runs: `execve("/bin/sh", 0, 0)`.

`main` in slot 1 does double duty — the loop's write engine *and* the bounce
that realigns `rsp` onto the chain. No stack leak is required because `rbp` is a
known static address.

> **Variant:** the final write can instead be 16 bytes to `0x4B40F0`, setting
> slot 0 = `leave;ret` and slot 1 = a bare `ret`. The `leave;ret` already parks
> `rsp` at slot 2, so the `ret` steps straight into the chain — skipping the
> `main` bounce entirely.

See `exploit.py`; gadgets are resolved with pwntools' `ROP`.

## References

- <https://0xfeebe.medium.com/3x17-pwnable-tw-7713f7d41ffa>
- <https://xuanxuanblingbling.github.io/ctf/pwn/2019/09/06/317/>
