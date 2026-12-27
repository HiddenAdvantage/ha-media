set -e
O=/mnt/user-data/outputs;CT=1308;END=1563
python3 b.py go
SW=$(python3 -c "import json;w=json.load(open('w.json'));print(round(w[185]['start']-.04-$CT/30,3))")
ffmpeg -v error -y -framerate 30 -loop 1 -t 12 -i c0.png -framerate 30 -loop 1 -t 12 -i c1.png -filter_complex "[0][1]overlay=enable='gte(t,$SW)',format=yuv420p" -frames:v $((END-CT)) -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p -r 30 -video_track_timescale 15360 cv.mp4
printf "file pv.mp4\nfile cv.mp4\n" > l.txt; ffmpeg -v error -y -f concat -i l.txt -c copy all.mp4
T=$(python3 -c "print($END/30)"); ffmpeg -v error -y -i voice.wav -af "alimiter=limit=0.84:level=false,apad=whole_dur=$T" -t $T -ar 48000 -ac 2 full.wav
ffmpeg -v error -y -i all.mp4 -i full.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $O/Steve-Feelings-In-Charge.mp4
cutp(){ s=$(python3 -c "print($1/30)"); d=$(python3 -c "print(($2-$1)/30)"); ffmpeg -v error -y -ss $s -t $d -i full.wav p.wav; ffmpeg -v error -y -ss $s -i all.mp4 -i p.wav -frames:v $(($2-$1)) -map 0:v -map 1:a -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$O/$3"; }
cutp 0 113 Steve-Part-1-Hook.mp4; cutp 113 853 Steve-Part-2-Story.mp4; cutp 853 $CT Steve-Part-3-Fix.mp4; cutp $CT $END Steve-Part-4-CTA.mp4
for f in $O/Steve-Feelings-In-Charge.mp4 $O/Steve-Part*.mp4; do echo $(basename $f) $(ffprobe -v error -show_entries stream=codec_type,duration -of csv=p=0 $f | tr '\n' ' '); done
