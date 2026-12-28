cd tk/$1; v/bin/python ../../align2.py > al.txt 2>&1; echo $1 $(grep match al.txt)
