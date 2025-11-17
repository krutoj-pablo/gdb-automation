import gdb

class ConnectRemote(gdb.Command):
    """Connect to a remote target at localhost:1234"""

    def __init__(self):
        super(ConnectRemote, self).__init__("trl", gdb.COMMAND_USER)

    def invoke(self, arg, from_tty):
        try:
            gdb.execute("target remote localhost:1234")
            print("[*] Connected to remote target at localhost:1234")
        except gdb.error as e:
            print(f"[!] Failed to connect: {e}")

ConnectRemote()
