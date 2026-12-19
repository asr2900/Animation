import json
import os
import subprocess
import sys

def render_all():
    with open("configs/render_config.json", "r") as f:
        config = json.load(f)

    res_x = config["resolution"]["width"]
    res_y = config["resolution"]["height"]
    fps = config["fps"]
    engine = config["render_engine"]

    for shot in config["shots"]:
        out_dir = shot["output_dir"]
        os.makedirs(out_dir, exist_ok=True)
        
        python_expr = (
            f"import bpy; "
            f"s = bpy.context.scene; "
            f"s.render.engine = '{engine}'; "
            f"s.render.resolution_x = {res_x}; "
            f"s.render.resolution_y = {res_y}; "
            f"s.render.fps = {fps}; "
            f"s.frame_start = {shot['frame_start']}; "
            f"s.frame_end = {shot['frame_end']}; "
            f"s.render.filepath = '{os.path.abspath(out_dir)}/frame_'"
        )

        cmd = [
            "blender",
            "--background", shot["scene_file"],
            "--python-expr", python_expr,
            "--render-anim"
        ]
        print(f"Rendering {shot['id']}...")
        subprocess.run(cmd, check=True)

if __name__ == "__main__":
    render_all()
