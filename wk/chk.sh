cd /home/claude/reels2; V=$1
T=$(python3 -c "import json;t=json.load(open('tl_$V.json'));print(','.join(['0']+[str(round(x['t0']+0.6,2)) for x in t['sent']]))")
rm -rf s; node render.js $V sample $T >/dev/null 2>&1
ls s/${V}_*.jpg | sort -t_ -k2 -g | head -40 > /tmp/claude-0/l.txt
python3 - <<P
import subprocess
fs=[l.strip() for l in open('/tmp/claude-0/l.txt')]
fs=sorted(fs,key=lambda f:float(f.rsplit('_',1)[1][:-4]))
args=[];[args.extend(['-i',f]) for f in fs]
n=len(fs);cols=7;rows=(n+cols-1)//cols
lay='|'.join(f'{(i%cols)*270}_{(i//cols)*480}' for i in range(n))
fc=''.join(f'[{i}]scale=270:480[s{i}];' for i in range(n))+''.join(f'[s{i}]' for i in range(n))+f'xstack=inputs={n}:layout={lay}:fill=black'
subprocess.run(['ffmpeg','-y','-v','error']+args+['-filter_complex',fc,'wk/chk_$V.jpg'])
print(n)
P
