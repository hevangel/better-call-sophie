# Mix the OP opening titles with ffmpeg (traditional tools only).
# Picture: the locked cut, copied without re-encoding. Music: the theme's TV edit.
# Effects: each shot's own Flow sound (chalk scrape, train clicks, sign buzz...), cut to the
# same frames as the picture, lifted by -FxGain dB and kept well under the music.
# Master: loudnorm to -14 LUFS, true peak -1.5 dB, as for D01.
#
# Mix v01 was made with:
#   ./scripts/op_mix.ps1 -Out production/exports/demo-op-mix/demo-op-mix-v01.mp4
# Needs ffmpeg on PATH.
param([string]$Cut = 'production/exports/demo-op-roughcut/demo-op-roughcut-v02.mp4',
      [string]$Music = 'production/exports/demo-op-theme/demo-op-theme-v03-tv-edit-v01.mp3',
      [double]$FxGain = 8, [double]$Duration = 33, [Parameter(Mandatory)] [string]$Out)
$ErrorActionPreference = 'Stop'
Set-Location (Split-Path $PSScriptRoot -Parent)   # run from the repo root
New-Item -ItemType Directory -Force (Split-Path $Out) | Out-Null
# The picture's cut list (production/shot-lists/demo/demo-op.md): shot, first frame, length in frames at 24 fps.
$cuts = @(@(1,0,96), @(2,24,93), @(3,0,92), @(4,12,91), @(5,0,92), @(6,36,93), @(7,12,91), @(8,125,46), @(9,0,98))
$inputs = @('-i', $Cut, '-i', $Music)
$fc = @(); $labels = ''; $i = 2
foreach ($c in $cuts) {
  $inputs += '-i'; $inputs += "production/exports/demo-op-sh0$($c[0])/demo-op-sh0$($c[0])-v01.mp4"
  $start = $c[1] / 24; $len = $c[2] / 24
  # 10 ms fades at each cut so the joins don't click.
  $fc += "[$($i):a]aresample=48000,atrim=start=$($start):duration=$($len),asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st=$($len - 0.01):d=0.01[fx$i]"
  $labels += "[fx$i]"; $i++
}
$fc += "$($labels)concat=n=$($cuts.Count):v=0:a=1,volume=$($FxGain)dB,apad=whole_dur=$Duration[fx]"
$fc += "[1:a]aresample=48000,apad=whole_dur=$Duration[mus]"
$fc += "[mus][fx]amix=inputs=2:normalize=0,atrim=duration=$Duration,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
ffmpeg -v error -y @inputs -filter_complex ($fc -join ';') -map 0:v -map '[a]' -t $Duration -c:v copy -c:a aac -b:a 192k -ar 48000 $Out
ffprobe -v error -show_entries format=duration -of csv=p=0 $Out
ffmpeg -hide_banner -i $Out -af ebur128=framelog=quiet:peak=true -f null - 2>&1 | Select-String 'I:\s+(-?[\d.]+) LUFS|Peak:' | Select -Last 2 | % Line
