#!/bin/bash

docker build -t mycaddy . && docker run --name mycaddy --network host mycaddy

# FLAG: netsec{UDP_bu7_w1th_f33l1ng5_ba91f2f8}
