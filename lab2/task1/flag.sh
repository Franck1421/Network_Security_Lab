#!/bin/bash

# Second technique: SYN signature

while IFS= read -r line; do
    echo "Processing: $line"
    tshark -r task1.pcap -T fields -e http.request.line -Y "(tcp.stream==$line)" | grep -oE "([0-9]-[0-9abcdef]{6})" >> temp.txt #For each row use a grep to select the X-Trace value and put it into temp.txt
done < <(tshark -r task1.pcap -T fields -e tcp.stream -Y "(tcp.options.mss_val == 1420) && (tcp.window_size_value == 64240) && (tcp.option_len == 3) && (ip.ttl==63)") #Loop through each row resulting from this command which selects all tcp stream with the given parameters. These parameters were taken manually from the pcap using Wireshark from the POST request to /admin/login .

# Do some string manipulation to print the flag
cat temp.txt | sort | uniq | grep -oE "[0-9abcdef]{6}" | paste -sd "" | sed -E "s/(.+)/netsec{\1}/g" > flag.txt
cat flag.txt
rm temp.txt

# FLAG: netsec{f27fda8972074c99a50e0a12fbe9c86c7ec211ef18c3daf2}
