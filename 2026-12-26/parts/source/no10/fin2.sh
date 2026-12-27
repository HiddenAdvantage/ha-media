set -e
O=/mnt/user-data/outputs
python3 - > v.sh <<'P'
import json
D=json.load(open('j.json'))['shift'];w=json.load(open('w_old.json'))
CT=round((41.6+D)*30);E=round((49.17+D+1.0)*30);SW=(w[183]['start']-.04+D)-CT/30
print(f'CT={CT}\nEND={E}\nSW={SW:.3f}')
P
. ./v.sh; cat v.sh
N=$((END-CT))
ffmpeg -v error -y -framerate 30 -loop 1 -t 12 -i c0.png -framerate 30 -loop 1 -t 12 -i c1.png -filter_complex "[0][1]overlay=enable='gte(t,$SW)',format=yuv420p" -frames:v $N -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p -r 30 -video_track_timescale 15360 cv.mp4
printf "file p1v.mp4\nfile p2v.mp4\nfile cv.mp4\n" > l.txt; ffmpeg -v error -y -f concat -i l.txt -c copy all.mp4
T=$(python3 -c "print($END/30)"); ffmpeg -v error -y -i voice.wav -af "alimiter=limit=0.84:level=false,apad=whole_dur=$T" -t $T -ar 48000 -ac 2 full.wav
X=1.12
ffmpeg -v error -y -i all.mp4 -vf "setpts=PTS/$X,fps=30" -an -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p fast.mp4
ffmpeg -v error -y -i full.wav -af "atempo=$X" -ar 48000 fast.wav
ffmpeg -v error -y -i fast.mp4 -i fast.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $O/Building-Instead-of-Selling.mp4
python3 - $CT $END <<'P' > b.sh
import json,sys
r=lambda n:round(n/1.12);print('A=%d\nB=%d\nC=%d'%(r((8.7333+json.load(open('j.json'))['shift'])*30),r(int(sys.argv[1])),r(int(sys.argv[2]))))
P
. ./b.sh; cat b.sh
cutp(){ s=$(python3 -c "print($1/30)"); d=$(python3 -c "print(($2-$1)/30)"); ffmpeg -v error -y -ss $s -t $d -i fast.wav p.wav; ffmpeg -v error -y -ss $s -i fast.mp4 -i p.wav -frames:v $(($2-$1)) -map 0:v -map 1:a -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$O/$3"; }
cutp 0 $A Selling-Part-1-Hook-and-Bridge.mp4; cutp $A $B Selling-Part-2-Meat.mp4; cutp $B $C Selling-Part-3-CTA.mp4
for f in Building-Instead-of-Selling Selling-Part-1-Hook-and-Bridge Selling-Part-2-Meat Selling-Part-3-CTA; do echo $f $(ffprobe -v error -show_entries stream=nb_frames,duration -of csv=p=0 $O/$f.mp4 | tr '\n' ' '); done
