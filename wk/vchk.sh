cd /home/claude/reels2; V=$1; mkdir -p /tmp/claude-0/vc; rm -f /tmp/claude-0/vc/*
T=$(python3 -c "import json;t=json.load(open('tl_$V.json'));print(' '.join(['0']+[str(round(x['t0']+0.5,2)) for x in t['sent']]))")
i=0; for t in $T; do ffmpeg -y -v error -ss $t -i out/$V.mp4 -frames:v 1 -vf scale=180:320 /tmp/claude-0/vc/$(printf %02d $i).jpg; i=$((i+1)); done
ffmpeg -y -v error -pattern_type glob -i '/tmp/claude-0/vc/*.jpg' -vf tile=9x2 -frames:v 1 wk/vchk_$V.jpg
