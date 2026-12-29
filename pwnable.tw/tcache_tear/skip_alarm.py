import gdb

gdb.execute("b *0x00000000004009A6")  # before signal
gdb.execute("b *0x00000000004009BC")  # call alarm
gdb.execute("b *0x0000000000400C54")  # call free

# start the program
gdb.execute("run")
# hit the first breakpoint and overwrite the return address to skip `alarm()`
gdb.execute("set $rip = 0x00000000004009C1")

# keep running
gdb.execute("c")
