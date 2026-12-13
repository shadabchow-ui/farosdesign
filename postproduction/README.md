# Post-production

Use FFmpeg or an NLE for deterministic assembly and Remotion or an equivalent motion tool for reusable titles. Keep the highest-quality sources. Use one continuous licensed soundtrack, not disconnected generated music. Normalize frame dimensions and FPS before concatenation. Do not stretch input aspect ratios or silently crop important content. Add subtitles when speech exists; provide transcript or descriptive copy for silent visual stories.

Example local command (requires FFmpeg; paths are placeholders):
```sh
ffmpeg -n -i part1.mp4 -i part2.mp4 -filter_complex "[0:v]scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30,setsar=1[v0];[1:v]scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30,setsar=1[v1];[v0][v1]concat=n=2:v=1:a=0[v]" -map "[v]" -c:v libx264 -crf 17 -pix_fmt yuv420p -movflags +faststart master_silent.mp4
```
This creates a silent master. Audio mixing, final typography, review and delivery are separate steps. Upscaling cannot restore missing source detail.

Review output with ffprobe and visually inspect the entire film. Archive versioned masters, source checksums and approval record.