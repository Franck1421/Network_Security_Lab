#!/bin/bash

# Select the packets with the given ja4 found manually with Wireshark in the Client Hello of a connection to syncbridge.example, then do some string manipulation to show the flag

tshark -r task2.pcap -T fields -e tls.handshake.extensions_server_name -Y "tls.handshake.ja4 == \"t13d1516h2_8daaf6152771_9829734ff3cf\"" | grep -oE "^([0-9]|\w)+" | paste -sd "" | sed -E "s/(.+)/netsec{\0}/g" > flag.txt
cat flag.txt
# First part filters the packets for the calculated ja4 found in the Client Hello of a connection to syncbridge.example and shows them
# Grep, paste and sed are used just to display the flag correctly  
