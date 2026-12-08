# Solve

## Analysis
Run this command:
```sh
tshark -r capture-5.pcap -T fields -e frame.number -e wlan.ta -e wlan.ccmp.extiv -e wlan.fc.protected -e wlan.fc.retry -e eapol -e data.data -e frame.len > output.txt
```
This will create a _output.txt_ file with the list of frames with the specified columns.
Manually search the frame with the longest data field (that is the frame 206). This is sufficient to find the frame which contains the ciphered _expense-form.txt_ . Now memorize its MAC address (`8c:85:90:6d:80:57`) and PN (`0x000000000010`). Look for a frame with the field _wlan.fc.retry_ set to True (frame 438) which evidences the moment of the replay. Starting from it look for a frame with the same MAC address and PN found before (frame 455).

## Cyberchef
Open Cyberchef.org and put two XOR operators one with the key set to the data.data value of frame 206 and one with the key set to the data.data value of frame 455. In the input field copy and paste the entire _expense-form.txt_ . In the output can be seen a part of the request decrypted, but it is still not completely decrypted because the first 48 bytes of the data.data fields contains protocols headers data, so adding random 48 chars at the beginning of the input field gives the request completely decrypted and the flag `netsec{07fe98579a43d845136a7995a309ce35}` .
