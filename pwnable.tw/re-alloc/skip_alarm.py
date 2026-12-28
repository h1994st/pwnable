import gdb

gdb.execute("b *0x0000000000401241")  # before signal
gdb.execute("b *0x0000000000401257")  # call alarm

# start the program
gdb.execute("run")
# hit the first breakpoint and overwrite the return address to skip `alarm()`
gdb.execute("set $rip = 0x000000000040125C")

# keep running
gdb.execute("c")
