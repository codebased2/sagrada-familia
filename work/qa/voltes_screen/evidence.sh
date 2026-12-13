set -eu
cd qa/voltes_screen
ffmpeg -nostdin -loglevel error -y -framerate 24 -start_number 803 -i f%03d.png -vf 'crop=380:230:180:0,tile=3x2:padding=4:color=white' -frames:v 1 rings_803-808.png
ffmpeg -nostdin -loglevel error -y -framerate 24 -start_number 831 -i f%03d.png -vf 'crop=360:246:180:0,tile=3x2:padding=4:color=white' -frames:v 1 vault_831-836.png
ffmpeg -nostdin -loglevel error -y -framerate 24 -start_number 777 -i f%03d.png -vf 'crop=260:226:224:0,tile=4x2:padding=4:color=white' -frames:v 1 decking_777-784.png
