# usage: get.sh name url
cd /home/claude/reels2; curl -s -o raw/$1.png "$2" && ffmpeg -y -v error -i raw/$1.png -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" -q:v 2 img/$1.jpg && echo ok $1
