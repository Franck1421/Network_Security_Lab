# Solve
Use aircrack-ng to crack the WiFi password. To do it first you need to generate a list of all possible password combinations.
```python
f = open("wordlist.txt","w")
for i in range(0,1000000):
    s = "Acme"+str(i).zfill(6)
    s += "\n"
    f.write(s)
f.close()
```
Using this simple script a _wordlist.txt_ file is generated.

Run aircrack-ng with these options:
```sh
aircrack-ng -w wordlist.txt capture-5.pcap
```
Then select the first BSSID (the one with the value `00:1A:1E:06:6A:7C`) and let it bruteforce the WiFi password. 

The WiFi password is: Acme457020

Now open the capture file with Wireshark and go to Preferences -> Protocols -> IEE802.11 and add as a decryption key the wpa password found. Now filter with `http` to only show the HTTP decrypted packets and look for a POST request to /api/notes, in its body there will be the flag `netsec{07b881c90055562ab574a0441c36922a}`.
