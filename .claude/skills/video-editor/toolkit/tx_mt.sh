source ~/.claude/skills/editor-v1/scripts/env.sh
mkdir -p ~/.cache/editor-v1/tmp; export TMPDIR=$HOME/.cache/editor-v1/tmp
M=~/editor-v1/mt
for n in 0 1 2; do
  ffmpeg -nostdin -loglevel error -y -i $M/audio/vo$n.wav -ac 1 -ar 16000 $M/audio/v16_$n.wav
  rm -rf $M/audio/t$n; mkdir $M/audio/t$n; ( cd $M/audio/t$n; npx -y hyperframes@$HF_VERSION transcribe $M/audio/v16_$n.wav -d . --json >/dev/null 2>&1 )
  cp $M/audio/t$n/transcript.json $M/audio/tx_mt$n.json
done
ls -la $M/audio/tx_mt*.json
