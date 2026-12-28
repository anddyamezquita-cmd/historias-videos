mkdir -p tk; d=tk/$1_$3; mkdir -p $d; cp $1/script.json $d/; for f in fonts voices wm v; do ln -sfn ../../$f $d/$f; done
cd $d; v/bin/python ../../tts2.py $2 2>/dev/null | sed "s/^/$1 $3 /"
