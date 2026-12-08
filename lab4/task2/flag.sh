#!/bin/bash

tshark -r capture-5.pcap -T fields -Y "btatt" -e btatt.opcode -e btatt.handle -e btatt.value > capture.txt
python ./solve.py

# netsec{cr32_1s_n0t_4_m4c_cfea0d0f}
