import socket

def show():

    print()
    print("MicroInterface")
    print("=" * 40)

    print("Hostname :", socket.gethostname())

    try:
        print("FQDN     :", socket.getfqdn())
    except:
        pass

    print()

    try:
        for info in socket.getaddrinfo(socket.gethostname(), None):

            addr = info[4][0]

            print(addr)

    except Exception as e:

        print(e)
