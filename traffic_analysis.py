import pyshark

cap = pyshark.FileCapture('sample_pcap.pcap')
print("First 10 Packet Summary:")

for packet in cap[:10]:  
    try:
        print(f"Time: {packet.sniff_time}, Protocol: {packet.highest_layer}, Src: {packet.ip.src}, Dst: {packet.ip.dst}")
    except AttributeError:
        continue
