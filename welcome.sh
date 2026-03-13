#!/bin/bash

echo welcome to $TERM !

if [ "$TERM" == "xterm-kitty" ]; then
   cat ~/.config/kitty/rkejrk-kitty/help.txt
fi
