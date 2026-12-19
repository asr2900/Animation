import json
import os
import subprocess

def assemble():
    with open("configs/render_config.json", "r") as f:
        config = json.load(f)

    fps = config["fps"]
    concat_list_path = "output/concat_list.txt"
    os.makedirs("output", exist_ok=True)

    shot_videos = []
    for shot in config["shots"]:
        vid_path = f"output/{shot['id']}.mp4"
        cmd = [
            "ffmpeg", "-y",
            "-framerate", str(fps),
            "-i", f"{shot['output_dir']}/frame_%04d.png",
            "-c:v", "libx264", "-pix_fmt", "yuv420p",
            vid_path
        ]
        subprocess.run(cmd, check=True)
        shot_videos.append(vid_path)

    with open(concat_list_path, "w") as f:
        for v in shot_videos:
            f.write(f"file '{os.path.abspath(v)}'\n")

    final_cmd = [
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", concat_list_path,
        "-i", config["audio_file"],
        "-vf", f"ass={config['subtitle_file']}",
        "-c:v", "libx264", "-c:a", "aac", "-shortest",
        config["final_output"]
    ]
    subprocess.run(final_cmd, check=True)
    print(f"Done! Final video saved to {config['final_output']}")

if __name__ == "__main__":
    assemble()
