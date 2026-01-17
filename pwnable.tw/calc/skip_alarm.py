import gdb

gdb.execute("b *0x0804945B")  # before alarm
gdb.execute("b *0x08049494")  # after alarm
# gdb.execute("b eval")
# gdb.execute("b *0x08049411")  # while calling printf
gdb.execute("b *0x08049433")  # return from calc to main

# start the program
gdb.execute("run")
# hit the first breakpoint and overwrite the return address to skip `alarm()`
gdb.execute("set $eip = 0x0804947B")

# keep running
gdb.execute("c")
