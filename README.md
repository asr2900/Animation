# Cel-Shaded 3D Animation Render Pipeline

Pipeline otomatis untuk merender video animasi 3D vertikal (rasio 9:16) bergaya *cel-shaded* / anime menggunakan Blender (headless) dan FFmpeg.

## Struktur Repositori

```text
Animation/
├── assets/
│   ├── characters/            # File .blend karakter (rigged)
│   ├── scenes/                # File .blend environment & shot
│   └── audio/                 # File audio (.wav/.mp3) & subtitle (.ass)
├── configs/
│   └── render_config.json     # Konfigurasi resolusi, FPS, daftar shot, & output
├── scripts/
│   ├── render_shots.py        # Skrip render Blender headless
│   └── assemble_video.py      # Skrip penggabungan frame, audio, & subtitle (FFmpeg)
└── README.md
