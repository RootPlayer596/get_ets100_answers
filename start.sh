#!/bin/bash
cp -f /storage/emulated/0/iiiii....nn/get_ets100_answer/rish /data/data/com.termux/files/home 
cp -f /storage/emulated/0/iiiii....nn/get_ets100_answer/rish_shizuku.dex /data/data/com.termux/files/home
export PATH="$PATH:/data/data/com.termux/files/home"
clear
python main.py
rm -rf /storage/emulated/0/iiiii....nn/get_ets100_answer/answers/*.json
rm -rf /data/data/com.termux/files/home/rish /data/data/com.termux/files/home/rish_shizuku.dex
