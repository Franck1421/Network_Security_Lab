# Solve
The first frames of the capture are ADV_IND packets. Look for the packet whose Device Name value is set to _ENV-MeetingRoom_. Note its Access Address (`0x8e89bed6`), then look for the CONNECT_IND packet with the same Access Address (frame 10). Note the new Access Address (`0x94c92229`) and apply the following Wireshark filter: `btle.access_address == 0x94c92229 && btatt.opcode==0x1b`. This will display all traffic on that connection. Use the following tshark command to extract all unique values and sort them by their first byte:
```sh
tshark -r capture-5.pcap  -T fields -e btatt.value -Y "btle.access_address == 0x94c92229 && btatt.opcode==0x1b" | uniq | sort
```
Paste the command output into the Cyberchef.org input field and apply the _From Hex_ operator. This will reveal the list of commands sent. Look for the flag in the output and remove any invisbile characters to obtain `netsec{d099ad383654593d3334e593a0664915}`.
