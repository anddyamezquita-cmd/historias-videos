cd $1; (echo "from lib import *"; cat new.py ../tail.py) > scenes.py
(echo "import sys;sys.path[:0]=['.','..']"; echo "from scenes import *"; cat ../cov.py cover.py) > cover_run.py
v/bin/python cover_run.py 2>&1 | grep -vi fontconfig | tail -4
v/bin/python ../sheet.py sh.png 0.6 $2 50 2>&1 | grep -vi fontconfig | tail -4
v/bin/python ../mixg.py 2>&1 | grep -vi fontconfig | tail -4
ffmpeg -v error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=7 -ar 48000 final.wav; ffmpeg -i final.wav -af ebur128=peak=true -f null - 2>&1 | grep -E 'I: |Peak:' | tail -2
