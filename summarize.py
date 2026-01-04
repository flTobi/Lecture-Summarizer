import os
import argparse
import config
from modules import audio, transcriber, llm, utils
from modules.utils import logger

def main():
    logger.info("Starting application...")

    parser = argparse.ArgumentParser(description="Automated Lecture Transcription & Summarization Pipeline")
    parser.add_argument("folder", help="Path to the folder containing video files")
    args = parser.parse_args()

    if not os.path.isdir(args.folder):
        logger.error("Invalid folder path.")
        return

    # 1. Load Resources
    try:
        prompt_template = utils.read_file(config.PROMPT_FILE)
    except FileNotFoundError:
        logger.error(f"Please create {config.PROMPT_FILE} with your instruction prompt.")
        return

    # Initialize Transcriber (Loads model into GPU memory once)
    asr_engine = transcriber.ParakeetTranscriber()
    
    # Initialize LLM
    try:
        summarizer_engine = llm.get_summarizer()
    except ValueError as e:
        logger.error(e)
        return

    # 2. Process Audio (Batch)
    logger.info("1. Processing audio...")
    mp3_files = audio.batch_convert_parallel(args.folder)

    # 3. Process Sequence: Transcribe -> Summarize -> Markdown
    for mp3_path in mp3_files:
        filename = os.path.basename(mp3_path)
        file_root = os.path.splitext(filename)[0]
        
        logger.info(f"--- Processing: {file_root} ---")

        # Step A: Transcribe
        transcript = asr_engine.transcribe(mp3_path)
        if not transcript:
            continue # Skip if transcription failed

        # Step B: Summarize
        summary = summarizer_engine.generate_summary(transcript, prompt_template)
        
        if summary:
            # Step C: Save to Markdown
            output_file = os.path.join(args.folder, config.OUTPUT_MARKDOWN_FILE)
            utils.append_to_markdown(output_file, header=file_root, content=summary)
            logger.info(f"✅ Summary saved to {output_file}")
        else:
            logger.error(f"Failed to summarize {filename}")

    logger.info("🏁 Pipeline completed.")

if __name__ == "__main__":
    main()
