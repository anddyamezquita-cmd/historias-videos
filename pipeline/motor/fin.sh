cd $1; for k in 0 1 2 3; do echo "file part${k}_4.mp4"; done > l.txt
ffmpeg -v error -y -f concat -i l.txt -i final.wav -c:v copy -c:a aac -b:a 192k -shortest base.mp4
bash /home/user/pipeline/miniatura_inicio.sh base.mp4 cover.png /home/user/$2.mp4
cp cover.png /home/user/${1}_portada.png
v/bin/python -c "
import json;print('\n'.join(x[1] for x in json.load(open('script.json'))))" > /home/user/$2.txt
echo $2 $(ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height -of csv=p=0 /home/user/$2.mp4)
