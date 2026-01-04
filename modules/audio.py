import os
import subprocess
import multiprocessing
from functools import partial
from .utils import logger
import config

def convert_single_file(video_file, folder_path):
    """Worker function for MP4 -> MP3."""
    video_path = os.path.join(folder_path, video_file)
    mp3_filename = os.path.splitext(video_file)[0] + ".mp3"
    mp3_path = os.path.join(folder_path, mp3_filename)

    if os.path.exists(mp3_path):
        logger.info(f"⏩ Skipping audio conversion: {video_file} (MP3 exists)")
        return mp3_path

    logger.info(f"🎵 Converting: {video_file}")
    
    try:
        command = [
            'ffmpeg', '-y',
            '-i', video_path,
            '-vn',                
            '-c:a', 'libmp3lame', 
            '-q:a', config.FFMPEG_QUALITY,          
            mp3_path
        ]
        # Run silently unless error
        subprocess.run(command, check=True, capture_output=True)
        return mp3_path
    except subprocess.CalledProcessError as e:
        logger.error(f"❌ Error converting {video_file}: {e}")
        return None

def batch_convert_parallel(folder_path):
    """Converts all MP4s in folder to MP3s using multiprocessing."""
    video_files = [f for f in os.listdir(folder_path) if f.lower().endswith('.mp4')]
    
    if not video_files:
        logger.warning("No MP4 files found.")
        return []

    logger.info(f"⚙️  Processing {len(video_files)} video files on {multiprocessing.cpu_count()} cores...")

    with multiprocessing.Pool(processes=multiprocessing.cpu_count()) as pool:
        worker = partial(convert_single_file, folder_path=folder_path)
        # We collect results to know which paths are valid
        results = pool.map(worker, video_files)

    # Return only successfully converted/existing paths
    return [r for r in results if r is not None]
