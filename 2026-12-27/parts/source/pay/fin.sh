set -e
O=/mnt/user-data/outputs;X=1.12
CT=1047;END=1280
python3 build.py go
SW=$(python3 -c "import json;w=json.load(open('w.json'));print(round(w[160]['start']-.04-$CT/30,3))")
ffmpeg -v error -y -framerate 30 -loop 1 -t 12 -i c0.png -framerate 30 -loop 1 -t 12 -i c1.png -filter_complex "[0][1]overlay=enable='gte(t,$SW)',format=yuv420p" -frames:v $((END-CT)) -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p -r 30 -video_track_timescale 15360 cv.mp4
printf "file pv.mp4\nfile cv.mp4\n" > l.txt; ffmpeg -v error -y -f concat -i l.txt -c copy all.mp4
T=$(python3 -c "print($END/30)"); ffmpeg -v error -y -i voice.wav -af "alimiter=limit=0.84:level=false,apad=whole_dur=$T" -t $T -ar 48000 -ac 2 full.wav
ffmpeg -v error -y -i all.mp4 -vf "setpts=PTS/$X,fps=30" -an -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p fast.mp4
ffmpeg -v error -y -i full.wav -af "atempo=$X" -ar 48000 fast.wav
ffmpeg -v error -y -i fast.mp4 -i fast.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $O/Payroll-Is-Friday.mp4
r(){ python3 -c "print(round($1/$X))"; }
A=$(r 320);B=$(r $CT);C=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 fast.mp4)
echo "cuts $A $B $C sw $SW"
cutp(){ s=$(python3 -c "print($1/30)"); d=$(python3 -c "print(($2-$1)/30)"); ffmpeg -v error -y -ss $s -t $d -i fast.wav p.wav; ffmpeg -v error -y -ss $s -i fast.mp4 -i p.wav -frames:v $(($2-$1)) -map 0:v -map 1:a -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$O/$3"; }
cutp 0 $A Payroll-Part-1-Hook-and-Bridge.mp4; cutp $A $B Payroll-Part-2-Meat.mp4; cutp $B $C Payroll-Part-3-CTA.mp4
for f in Payroll-Is-Friday Payroll-Part-1-Hook-and-Bridge Payroll-Part-2-Meat Payroll-Part-3-CTA; do echo $f $(ffprobe -v error -show_entries stream=codec_type,duration -of csv=p=0 $O/$f.mp4 | tr '\n' ' '); done
