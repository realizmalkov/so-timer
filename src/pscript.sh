#!/usr/bin/env bash
pyinstaller --add-data "../src/fonts/RobotoSerif-SemiBold.ttf:fonts" ../src/main.c/
tar -czf archive.tar.gz folder/ file.txt