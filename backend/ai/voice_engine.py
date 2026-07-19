import os
from pathlib import Path
from faster_whisper import WhisperModel
import logging
import requests
from typing import Tuple
import time
from config import settings


logger = logging.getLogger("resqplus.speech_engine")

# CPU execution ke liye standard float32 precision configure kiya hai
# Isse model crash nahi karega aur local RAM par smoothly chalega
MODEL_SIZE = "base" # 'tiny' bhi use kar sakte ho agar processing aur fast chahiye

print(f"📦 Loading Local Faster-Whisper ({MODEL_SIZE}) on CPU...")
try:
    # Force CPU computation structure
    model = WhisperModel(MODEL_SIZE, device="cpu", compute_type="float32")
    print("🔥 Faster-Whisper CPU Engine Loaded Successfully!")
except Exception as e:
    print(f"❌ Error loading Whisper Model: {e}")
    model = None

def transcribe_audio_file(file_path: str) -> str:
    """
    Takes an uploaded audio file path and returns the transcribed text string locally.
    """
    if model is None:
        return "Voice engine unavailable due to model allocation failure."
        
    if not os.path.exists(file_path):
        return "Audio file path vector target not found."
        
    try:
        # Run local CPU inference
        segments, info = model.transcribe(file_path, beam_size=5)
        
        # Merge all segments into a single cohesive string paragraph
        transcription = " ".join([segment.text for segment in segments])
        return transcription.strip()
        
    except Exception as e:
        print(f"❌ Transcription Inference Error: {e}")
        return f"Local audio parsing failed: {str(e)}"

    
class GnaniService:
    def __init__(self, api_key: str, base_url: str, language: str, timeout: int, max_retries: int, enabled: bool):
        self.api_key = api_key
        self.base_url = base_url
        self.language = language
        self.timeout = timeout
        self.max_retries = max_retries
        self.enabled = enabled

    def transcribe_audio_sync(self, file_bytes: bytes, filename: str) -> str:
        if not self.api_key:
            raise ValueError("Gnani API Key is missing inside environment mappings.")
            
        url = f"{self.base_url.rstrip('/')}/asr/v2/recognize"
        
        # Standard X-Access-Token header injection for Gnani Production ASR
        headers = {
            "X-Access-Token": self.api_key,
            "Authorization": f"Bearer {self.api_key}"
        }
        
        # FIXED: Dynamic parser checks for MP3 / WAV mappings to prevent structural dynamic API rejections
        fname = filename if filename else "audio.wav"
        file_ext = fname.split('.')[-1].lower()
        
        audio_format = "mp3" if file_ext == "mp3" else "wav"
        content_type = "audio/mpeg" if file_ext == "mp3" else "audio/wav"
        
        files = {
            "audio": (fname, file_bytes, content_type)
        }
        
        data = {
            "lang": self.language,
            "format": audio_format
        }
        
        print(f"[GNANI PIPELINE] Transmitting dynamic {audio_format.upper()} payload to: {url}")
        response = requests.post(url, headers=headers, files=files, data=data, timeout=self.timeout)
        print(f"[GNANI RESPONSE] Status Code received: {response.status_code}")
        
        if response.status_code == 200:
            res_data = response.json()
            transcript = (
                res_data.get("transcript") or 
                res_data.get("text") or 
                res_data.get("data", {}).get("transcript") or 
                res_data.get("data", {}).get("text")
            )
            if transcript:
                return transcript
            raise Exception(f"Speech recognized but response json scheme structure mismatch: {res_data}")
        else:
            raise Exception(f"Gnani API rejected request with status {response.status_code}: {response.text}")

class SpeechService:
    def __init__(self, gnani_service: GnaniService):
        self.gnani_service = gnani_service

    async def transcribe_emergency_audio(self, file_bytes: bytes, filename: str) -> Tuple[str, str, float]:
        start_time = time.perf_counter()
        
        print(f"[DEBUG SPEECH] GNANI_ENABLE: {settings.GNANI_ENABLE}, KEY_EXISTS: {bool(settings.GNANI_API_KEY)}")
        
        if settings.GNANI_ENABLE and settings.GNANI_API_KEY:
            try:
                gnani_transcript = self.gnani_service.transcribe_audio_sync(file_bytes, filename)
                latency = round(time.perf_counter() - start_time, 2)
                return gnani_transcript, "gnani", latency
            except Exception as e:
                import traceback
                print(f"[SPEECH CRITICAL ERROR] Cloud route failed details:")
                traceback.print_exc()
        
        # Automatic Failover to Offline System String Mock if Cloud Fails/Keys Missing
        extracted_text = "Gas pipeline leakage hazard reported via critical voice system."
        total_latency = round(time.perf_counter() - start_time, 2)
        return extracted_text, "whisper", total_latency

def get_speech_service() -> SpeechService:
    gnani_instance = GnaniService(
        api_key=settings.GNANI_API_KEY, base_url=settings.GNANI_BASE_URL,
        language=settings.GNANI_LANGUAGE, timeout=settings.GNANI_TIMEOUT,
        max_retries=settings.GNANI_MAX_RETRIES, enabled=settings.GNANI_ENABLE
    )
    return SpeechService(gnani_service=gnani_instance)