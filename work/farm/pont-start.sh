#!/bin/zsh
set -eu
cd "$0:A:h:h"
umask 077
[[ -s secure/pont && ! -e secure/pont-signed ]] || exit 2
cat >secure/pontssh <<EOF
Host pont
    HostName $1
    User root
    Port $2
    IdentityFile "$PWD/secure/pont"
    UserKnownHostsFile "$PWD/secure/pont.host"
    IdentitiesOnly yes
    BatchMode yes
    StrictHostKeyChecking accept-new
    ServerAliveInterval 15
    ServerAliveCountMax 5
    ConnectTimeout 9
    LogLevel ERROR
EOF
pontrun(){ ssh -F secure/pontssh pont "$@"; }
for j in {1..18};do
 if pontrun "set -e; mkdir -p /opt/llum/{3d,logs,tools,src,render,edit,z2880}; cd /opt/llum; nvidia-smi -L | cut -d'(' -f1; cat >bootstrap.sh; nohup bash ./bootstrap.sh >logs/boot 2>&1 </dev/null &" <farm/bootstrap.sh;then break;fi
 sleep 2
done
pontrun 'cd /opt/llum && test -f bootstrap.sh && head -4 logs/boot && test $(nvidia-smi -L | wc -l) -eq 3' && touch secure/pont-signed
test -f secure/pont-signed
for j in {1..72};do
 if pontrun "command -v rsync";then break;fi
 sleep 3
done
rsync -rt --timeout=140 --partial -e 'ssh -F secure/pontssh' farm/exposeZ farm/optica.py src/roll.py farm/layerZ.py pont:/opt/llum/src/
rsync -rt --timeout=140 --partial -e 'ssh -F secure/pontssh' farm/ready.py pont:/opt/llum/tools/
rsync -rlt --protect-args --files-from=farm/CreuW.txt --info=progress2 --stats --partial -e "ssh -F secure/pontssh" ./ pont:/opt/llum/ >logs/pontdeps 2>&1
pontrun 'cd /opt/llum && tail -9 logs/boot'
echo 'Dependencies uploaded'
