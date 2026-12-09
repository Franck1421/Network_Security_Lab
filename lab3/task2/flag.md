# Solve

## Analysis
Run this command:
```sh
tshark -r capture-5.pcap -T fields -e frame.number -e wlan.ta -e wlan.ccmp.extiv -e wlan.fc.protected -e wlan.fc.retry -e eapol -e data.data -e frame.len > output.txt
```
This will create a _output.txt_ file with the list of frames with the specified fields.
Manually search for the frame with the longest data field (frame 206). This is sufficient to identify the frame containing the encrypted _expense-form.txt_ file. Note down its MAC address (`8c:85:90:6d:80:57`) and PN (`0x000000000010`). Look for a frame with the _wlan.fc.retry_ field set to True (frame 438), which indicates that a replay has occurred. Starting from this frame, look for another frame with the same MAC address and PN identified earlier (frame 455).

## Cyberchef
Open CyberChef and add two XOR operations. Set the key of the first operation to the data.data value of frame 206 and the key of the second operation to the data.data value of frame 455. In the input field, copy and paste the entire contents of _expense-form.txt_. The output will show part of the decrypted request, but it will not be fully decrypted yet. This is because the first 48 bytes of the data.data fields contain protocol header information, so add 48 random characters to the input. This will allow the request to be fully decrypted, revealing the flag `netsec{07fe98579a43d845136a7995a309ce35}`
