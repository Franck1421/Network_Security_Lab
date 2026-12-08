# Solve
The first frames of the capture are ADV_IND packets so look for the one with Device Name value set to _ENV-MeetingRoom_. Take its Access Address value (`0x8e89bed6`) and look for the CONNECT_IND packet with the same Access Address value (frame 10). Take the new Access Address value (`0x94c92229`) and use the Wireshark filter `btle.access_address == 0x94c92229 && btatt.opcode==0x1b` which gives all traffic on that connection. Use this tshark command to get all unique values sorted by the first byte:
```sh
tshark -r capture-5.pcap  -T fields -e btatt.value -Y "btle.access_address == 0x94c92229 && btatt.opcode==0x1b" | uniq | sort
```
Put the command output in Cyberchef.org in the input field and apply the _From Hex_ operator, this will give the list of sent commands. Look for the flag in the output and remove invisbile characters, this will give `netsec{d099ad383654593d3334e593a0664915}`.
