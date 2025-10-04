#!/usr/bin/env python3
import os
import sys
import re
from pathlib import Path
import yt_dlp
from pydub import AudioSegment

class YouTubeMusicSplitter:
    def __init__(self, output_dir="./downloads"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.temp_dir = self.output_dir / "temp"
        self.temp_dir.mkdir(exist_ok=True)
        
    def parse_timestamps(self, timestamps_text):
        timestamps = []
        lines = timestamps_text.strip().split('\n')
        for line in lines:
            line = line.strip()
            if not line:
                continue
            # Regex revisado: aceita mm:ss ou hh:mm:ss (com zeros à esquerda ou não)
            pattern = r'(?:\d+\.\s*)?(\d{1,2}:\d{2}(?::\d{2})?)\s*[-–—]\s*(.+)'
            match = re.match(pattern, line)
            if match:
                time_str, title = match.groups()
                seconds = self.time_to_seconds(time_str.strip())
                if seconds is not None:
                    timestamps.append((seconds, title.strip()))
            else:
                print(f"Aviso: linha ignorada (formato incorreto): {line}")
        return sorted(timestamps, key=lambda x: x[0])

    def time_to_seconds(self, time_str):
        parts = time_str.split(':')
        try:
            if len(parts) == 2:  # mm:ss
                minutes, seconds = map(int, parts)
                return minutes * 60 + seconds
            elif len(parts) == 3:  # hh:mm:ss
                hours, minutes, seconds = map(int, parts)
                return hours * 3600 + minutes * 60 + seconds
            else:
                raise ValueError(f"Formato de tempo inválido: {time_str}")
        except Exception as e:
            print(f"Aviso: erro ao converter timestamp '{time_str}': {e}")
            return None

    def download_audio(self, youtube_url):
        print("🎵 Baixando áudio do YouTube...")
        ydl_opts = {
            'format': 'bestaudio/best',
            'extractaudio': True,
            'audioformat': 'mp3',
            'outtmpl': str(self.temp_dir / '%(title)s.%(ext)s'),
            'quiet': False,
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(youtube_url, download=False)
            video_title = info.get('title', 'Unknown')
            duration = info.get('duration', 0)
            print(f"📺 Título: {video_title}")
            print(f"⏱️  Duração: {duration//60}:{duration%60:02d}")
            ydl.download([youtube_url])
            for file in self.temp_dir.glob('*'):
                if file.is_file() and file.suffix in ['.webm', '.m4a', '.mp3', '.opus']:
                    return file, video_title
        raise FileNotFoundError("Arquivo de áudio não encontrado após download")

    def split_audio(self, audio_file, timestamps, album_name):
        print("✂️  Dividindo áudio em faixas...")
        audio = AudioSegment.from_file(str(audio_file))
        total_duration = len(audio) / 1000  # segundos
        output_folder = self.output_dir / self.sanitize_filename(album_name)
        output_folder.mkdir(exist_ok=True)

        tracks_created = []
        for i, (start_time, title) in enumerate(timestamps):
            end_time = timestamps[i + 1][0] if i + 1 < len(timestamps) else total_duration
            start_ms = start_time * 1000
            end_ms = min(end_time * 1000, len(audio))
            track = audio[start_ms:end_ms]
            track_number = f"{i+1:02d}"
            filename = f"{track_number} - {self.sanitize_filename(title)}.mp3"
            output_path = output_folder / filename
            track.export(
                str(output_path),
                format="mp3",
                tags={
                    "artist": "YouTube",
                    "album": album_name,
                    "title": title,
                    "track": f"{i+1}/{len(timestamps)}"
                }
            )
            duration_str = f"{(end_time - start_time)//60:.0f}:{(end_time - start_time)%60:02.0f}"
            print(f"✅ Faixa {track_number}: {title} ({duration_str})")
            tracks_created.append(str(output_path))
        return tracks_created, str(output_folder)

    def sanitize_filename(self, filename):
        sanitized = re.sub(r'[<>:"/\\|?*]', '_', filename)
        return sanitized.strip()

    def cleanup_temp(self):
        for file in self.temp_dir.glob('*'):
            file.unlink()
        self.temp_dir.rmdir()

    def process(self, youtube_url, timestamps_text):
        try:
            timestamps = self.parse_timestamps(timestamps_text)
            if not timestamps:
                raise ValueError("Nenhum timestamp válido encontrado")
            print(f"📋 Encontrados {len(timestamps)} timestamps válidos")
            audio_file, video_title = self.download_audio(youtube_url)
            tracks, output_folder = self.split_audio(audio_file, timestamps, video_title)
            self.cleanup_temp()
            print(f"\n🎉 Processo concluído!")
            print(f"📁 {len(tracks)} faixas criadas em: {output_folder}")
            return tracks, output_folder
        except Exception as e:
            print(f"❌ Erro: {str(e)}")
            return None, None

def main():
    print("🎵 YouTube Music Video Splitter")
    print("=" * 40)
    splitter = YouTubeMusicSplitter()
    youtube_url = input("🔗 Cole a URL do YouTube: ").strip()
    print("\n📝 Cole a lista de timestamps (formato: 0:00 - Título):")
    print("Exemplo:")
    print("0:00 - Primeira Música")
    print("3:45 - Segunda Música")
    print("7:30 - Terceira Música\n")
    print("Digite os timestamps (pressione Enter duas vezes para finalizar):")
    timestamps_lines = []
    while True:
        line = input()
        if line.strip() == "":
            break
        timestamps_lines.append(line)
    timestamps_text = "\n".join(timestamps_lines)
    if not timestamps_text.strip():
        print("❌ Nenhum timestamp fornecido!")
        return
    tracks, output_folder = splitter.process(youtube_url, timestamps_text)
    if tracks:
        print("\n✅ Faixas criadas:")
        for track in tracks:
            print(f"  - {track}")

if __name__ == "__main__":
    main()
