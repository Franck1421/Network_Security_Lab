# Solve
Use aircrack-ng to crack the WiFi password. First, you need to generate a wordlist containing all possible password combinations.
```python
f = open("wordlist.txt","w")
for i in range(0,1000000):
    s = "Acme"+str(i).zfill(6)
    s += "\n"
    f.write(s)
f.close()
```
Running this Python script generates a file named wordlist.txt.

Next, run Aircrack-ng with the following options:
```sh
aircrack-ng -w wordlist.txt capture-5.pcap
```
Then, select the first BSSID (the one with the value 00:1A:1E:06:6A:7C) and let Aircrack-ng attempt to crack the Wi-Fi password.

The WiFi password is: Acme457020

Now, open the capture file in Wireshark and navigate to Preferences -> Protocols -> IEEE 802.11. Add the recovered WPA password as a decryption key.
Next, apply the `http` display filter to show only decrypted HTTP packets. Look for a POST request to /api/notes. The request body contains the flag `netsec{07b881c90055562ab574a0441c36922a}`.
