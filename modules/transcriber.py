    
import os
import torch
import sys
import gc
from pydub import AudioSegment
from nemo.collections.asr.models import ASRModel
from .utils import logger
import config

class ParakeetTranscriber:
    def __init__(self):
        if not torch.cuda.is_available():
            logger.error("❌ CUDA is not available. This pipeline requires a GPU. Exiting.")
            sys.exit(1)           
        self.device = "cuda"

        logger.info(f"🚀 Loading Parakeet Model ({config.ASR_MODEL_NAME}) on {self.device}...")
        self.model = ASRModel.from_pretrained(model_name=config.ASR_MODEL_NAME)
        self.model.eval()
        self.model.to(self.device)

    def preprocess_audio(self, audio_path):
        """Ensures audio is 16kHz mono WAV for optimal NeMo performance."""
        # NeMo accepts WAV files best. We convert MP3 to a temp WAV.
        temp_wav = audio_path.replace(".mp3", ".temp_16k.wav")
        
        audio = AudioSegment.from_file(audio_path)
        
        # Resample and Mono
        if audio.frame_rate != config.SAMPLE_RATE:
            audio = audio.set_frame_rate(config.SAMPLE_RATE)
        if audio.channels > 1:
            audio = audio.set_channels(1)
            
        audio.export(temp_wav, format="wav")
        return temp_wav, audio.duration_seconds

    def transcribe(self, audio_path):
        txt_path = os.path.splitext(audio_path)[0] + ".txt"
        
        if os.path.exists(txt_path):
            logger.info(f"⏩ Skipping transcription: {os.path.basename(audio_path)} (TXT exists)")
            with open(txt_path, 'r', encoding='utf-8') as f:
                return f.read()

        logger.info(f"🎙️  Transcribing: {os.path.basename(audio_path)}")
        
        # 1. Preprocess
        wav_path, duration = self.preprocess_audio(audio_path)
        
        try:
            # 2. Configure for Long Audio
            if duration > 480: # > 8 minutes
                self.model.change_attention_model("rel_pos_local_attn", [256, 256])
                self.model.change_subsampling_conv_chunking_factor(1)
            else:
                self.model.change_attention_model("rel_pos")
                self.model.change_subsampling_conv_chunking_factor(-1)

            # 3. Transcribe
            self.model.to(torch.bfloat16 if self.device == 'cuda' else torch.float32)
            
            # NeMo expects a list of paths
            output = self.model.transcribe([wav_path])
            
            if output and isinstance(output, list) and len(output) > 0:
                hypothesis = output[0]
                # TDT models return a Hypothesis object; we need the text property
                if hasattr(hypothesis, 'text'):
                    transcript_text = hypothesis.text
                else:
                    transcript_text = str(hypothesis)
            else:
                raise ValueError("Model returned empty output")

            # 4. Save Text
            with open(txt_path, 'w', encoding='utf-8') as f:
                f.write(transcript_text)
            
            return transcript_text

        except Exception as e:
            logger.error(f"❌ Transcription failed for {audio_path}: {e}")
            return None
        finally:
            # Cleanup temp file
            if os.path.exists(wav_path):
                os.remove(wav_path)
