"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                    🎯 CHEAT ALL LALA - PRANAY M 🎯                           ║
║                    Professional Edition - Multi-Model                        ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  ✓ Hidden from screen sharing (Zoom, Meet, Teams)                            ║
║  ✓ System audio capture (WASAPI Loopback)                                    ║
║  ✓ Multi-Model: OpenAI GPT-4o/4-turbo/3.5 + Google Gemini Pro/Flash          ║
║  ✓ Professional UI with customizable themes                                  ║
║  ✓ Real-time transcription + Auto-answer                                     ║
║  ✓ Interview logging & feedback analysis                                     ║
║                                                                              ║
║  Requirements: pip install openai google-genai pyaudiowpatch numpy           ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import os
import sys
import json
import ctypes
import threading
import time
import wave
import tkinter as tk
from tkinter import ttk, messagebox, colorchooser
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import Optional, List, Dict, Callable
import io
import re

# ══════════════════════════════════════════════════════════════════════════════
# CONFIGURATION
# ══════════════════════════════════════════════════════════════════════════════

APP_NAME = "Cheat All Lala - Pranay M"
VERSION = "1.0.0"
CONFIG_DIR = Path.home() / ".cheat_all_lala"
CONFIG_FILE = CONFIG_DIR / "config.json"
LOGS_DIR = CONFIG_DIR / "sessions"

# Windows API
WDA_EXCLUDEFROMCAPTURE = 0x00000011

# Audio
SAMPLE_RATE = 16000
CHANNELS = 1
CHUNK_DURATION = 4

# Available Models
MODELS = {
    "OpenAI": {
        "gpt-4o": "GPT-4o (Recommended)",
        "gpt-4o-mini": "GPT-4o Mini (Fast & Cheap)",
        "o1": "O1 (Reasoning, Best)",
        "o1-mini": "O1 Mini (Reasoning, Fast)",
        "gpt-4-turbo": "GPT-4 Turbo",
        "gpt-3.5-turbo": "GPT-3.5 Turbo (Budget)",
    },
    "Gemini": {
        "gemini-2.5-pro": "Gemini 2.5 Pro (Best)",
        "gemini-2.5-flash": "Gemini 2.5 Flash (Fast)",
        "gemini-2.5-flash-lite": "Gemini 2.5 Flash Lite (Budget)",
        "gemini-2.0-flash": "Gemini 2.0 Flash (Stable)",
        "gemini-3-pro-preview": "Gemini 3 Pro (Preview)",
        "gemini-3-flash-preview": "Gemini 3 Flash (Preview)",
    }
}

# Default Theme
DEFAULT_THEME = {
    'bg_primary': '#0a0f1a',
    'bg_secondary': '#121a2e',
    'bg_tertiary': '#1a2540',
    'bg_card': '#0f1728',
    'text_primary': '#ffffff',
    'text_secondary': '#94a3b8',
    'text_muted': '#64748b',
    'accent_primary': '#3b82f6',
    'accent_success': '#10b981',
    'accent_warning': '#f59e0b',
    'accent_danger': '#ef4444',
    'accent_purple': '#8b5cf6',
    'border_color': '#1e3a5f',
    'opacity': 0.95
}

# Preset Themes
PRESET_THEMES = {
    "🌌 Midnight Pro": DEFAULT_THEME.copy(),
    "🖤 Obsidian": {
        'bg_primary': '#000000', 'bg_secondary': '#0a0a0a', 'bg_tertiary': '#141414',
        'bg_card': '#0a0a0a', 'text_primary': '#ffffff', 'text_secondary': '#a0a0a0',
        'text_muted': '#666666', 'accent_primary': '#00d4ff', 'accent_success': '#00ff88',
        'accent_warning': '#ffaa00', 'accent_danger': '#ff4444', 'accent_purple': '#aa66ff',
        'border_color': '#333333', 'opacity': 0.95
    },
    "🌲 Forest Night": {
        'bg_primary': '#0a1510', 'bg_secondary': '#0f1f18', 'bg_tertiary': '#152a20',
        'bg_card': '#0d1a14', 'text_primary': '#e8f5e9', 'text_secondary': '#a5d6a7',
        'text_muted': '#66bb6a', 'accent_primary': '#4caf50', 'accent_success': '#81c784',
        'accent_warning': '#ffb74d', 'accent_danger': '#e57373', 'accent_purple': '#ce93d8',
        'border_color': '#1b5e20', 'opacity': 0.95
    },
    "🍇 Royal Purple": {
        'bg_primary': '#0f0a1a', 'bg_secondary': '#1a1028', 'bg_tertiary': '#251540',
        'bg_card': '#120d20', 'text_primary': '#f3e8ff', 'text_secondary': '#c4b5fd',
        'text_muted': '#a78bfa', 'accent_primary': '#8b5cf6', 'accent_success': '#34d399',
        'accent_warning': '#fbbf24', 'accent_danger': '#f87171', 'accent_purple': '#a855f7',
        'border_color': '#4c1d95', 'opacity': 0.95
    },
    "🔥 Ember": {
        'bg_primary': '#1a0a0a', 'bg_secondary': '#2a1010', 'bg_tertiary': '#3a1515',
        'bg_card': '#200d0d', 'text_primary': '#fff5f5', 'text_secondary': '#fca5a5',
        'text_muted': '#f87171', 'accent_primary': '#ef4444', 'accent_success': '#4ade80',
        'accent_warning': '#fbbf24', 'accent_danger': '#dc2626', 'accent_purple': '#c084fc',
        'border_color': '#7f1d1d', 'opacity': 0.95
    },
    "☀️ Light Professional": {
        'bg_primary': '#f8fafc', 'bg_secondary': '#f1f5f9', 'bg_tertiary': '#e2e8f0',
        'bg_card': '#ffffff', 'text_primary': '#0f172a', 'text_secondary': '#475569',
        'text_muted': '#94a3b8', 'accent_primary': '#2563eb', 'accent_success': '#16a34a',
        'accent_warning': '#d97706', 'accent_danger': '#dc2626', 'accent_purple': '#7c3aed',
        'border_color': '#cbd5e1', 'opacity': 1.0
    },
}


# ══════════════════════════════════════════════════════════════════════════════
# DATA CLASSES
# ══════════════════════════════════════════════════════════════════════════════

@dataclass
class InterviewContext:
    company_name: str = ""
    role: str = ""
    interview_type: str = "Mixed"
    job_description: str = ""
    your_experience: str = ""
    focus_areas: List[str] = None
    
    def __post_init__(self):
        if self.focus_areas is None:
            self.focus_areas = []
    
    def to_prompt(self) -> str:
        parts = []
        if self.company_name:
            parts.append(f"Company: {self.company_name}")
        if self.role:
            parts.append(f"Role: {self.role}")
        if self.interview_type:
            parts.append(f"Interview Type: {self.interview_type}")
        if self.job_description:
            parts.append(f"Job Description: {self.job_description}")
        if self.your_experience:
            parts.append(f"Candidate Background: {self.your_experience}")
        if self.focus_areas:
            parts.append(f"Focus Areas: {', '.join(self.focus_areas)}")
        return "\n".join(parts)
    
    def get_filename_prefix(self) -> str:
        company = re.sub(r'[^\w\s-]', '', self.company_name or 'Unknown').strip().replace(' ', '_')
        role = re.sub(r'[^\w\s-]', '', self.role or 'Interview').strip().replace(' ', '_')
        return f"{company}_{role}"


# ══════════════════════════════════════════════════════════════════════════════
# CONFIG MANAGER
# ══════════════════════════════════════════════════════════════════════════════

class ConfigManager:
    def __init__(self):
        self.config = {
            'api_key': '',  # Legacy OpenAI key
            'openai_key': '',
            'gemini_key': '',
            'provider': 'OpenAI',
            'model': 'gpt-4o',
            'theme': DEFAULT_THEME.copy()
        }
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        LOGS_DIR.mkdir(parents=True, exist_ok=True)
        self._load()
    
    def _load(self):
        if CONFIG_FILE.exists():
            try:
                with open(CONFIG_FILE, 'r') as f:
                    saved = json.load(f)
                    self.config.update(saved)
                    # Migrate legacy api_key to openai_key
                    if saved.get('api_key') and not saved.get('openai_key'):
                        self.config['openai_key'] = saved['api_key']
            except Exception:
                pass
    
    def save(self):
        with open(CONFIG_FILE, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def get(self, key: str, default=None):
        return self.config.get(key, default)
    
    def set(self, key: str, value):
        self.config[key] = value
        # Keep api_key and openai_key in sync
        if key == 'openai_key':
            self.config['api_key'] = value
        elif key == 'api_key':
            self.config['openai_key'] = value
        self.save()
    
    def get_openai_key(self) -> str:
        """Get OpenAI key, checking both new and legacy locations."""
        return self.config.get('openai_key') or self.config.get('api_key') or ''
    
    @property
    def theme(self) -> dict:
        return self.config.get('theme', DEFAULT_THEME)
    
    @theme.setter
    def theme(self, value: dict):
        self.config['theme'] = value
        self.save()


# ══════════════════════════════════════════════════════════════════════════════
# AI PROVIDERS
# ══════════════════════════════════════════════════════════════════════════════

class AIProvider:
    """Base class for AI providers."""
    def get_answer(self, question: str, context: InterviewContext, history: list) -> str:
        raise NotImplementedError
    
    def generate_feedback(self, conversation: list, context: InterviewContext) -> str:
        raise NotImplementedError


class OpenAIProvider(AIProvider):
    """OpenAI GPT provider - simplified like the working version."""
    
    def __init__(self, api_key: str, model: str = "gpt-4o"):
        self.api_key = api_key
        self.model = model
        self.client = None
        self.history = []
        self._init_client()
    
    def _init_client(self):
        try:
            from openai import OpenAI
            self.client = OpenAI(api_key=self.api_key)
        except Exception as e:
            print(f"OpenAI init error: {e}")
    
    def _build_system_prompt(self, context: InterviewContext) -> str:
        base = """You are an expert interview coach providing real-time assistance.

## YOUR ROLE:
1. Provide CLEAR, CONCISE answers (30-60 seconds when spoken)
2. Use STAR method for behavioral questions
3. Be technically accurate with examples
4. Be confident and direct

## FORMAT:
- Start with KEY POINT
- Use **bold** for emphasis
- Use bullet points for lists
- Keep it brief but comprehensive"""

        context_info = context.to_prompt()
        if context_info:
            base += f"\n\n## CONTEXT:\n{context_info}"

        return base
    
    def get_answer(self, question: str, context: InterviewContext, history: list) -> str:
        if not self.client:
            return "Error: OpenAI not initialized. Check your API key."
        try:
            messages = [{"role": "system", "content": self._build_system_prompt(context)}]
            messages.extend(history[-6:])
            messages.append({"role": "user", "content": f"Question: {question}"})

            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=800
            )
            answer = response.choices[0].message.content
            return answer
        except Exception as e:
            return f"Error: {str(e)}"
    
    def generate_feedback(self, conversation: list, context: InterviewContext) -> str:
        if not self.client:
            return "Error: OpenAI not initialized"
        try:
            conv_text = "\n".join([f"{e['speaker']}: {e['content']}" for e in conversation])
            prompt = f"""Analyze this interview:

## CONTEXT:
{context.to_prompt()}

## CONVERSATION:
{conv_text}

## PROVIDE:
1. **Overall Score** (1-10)
2. **Strengths**
3. **Areas for Improvement**
4. **Recommendations**

Use markdown formatting."""

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=1500
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error: {str(e)}"


class GeminiProvider(AIProvider):
    """Google Gemini provider using new google.genai package."""
    
    def __init__(self, api_key: str, model: str = "gemini-2.5-flash"):
        self.api_key = api_key
        self.model = model
        self.client = None
        self._init_client()
    
    def _init_client(self):
        try:
            # Try new google.genai package first
            from google import genai
            self.client = genai.Client(api_key=self.api_key)
            self._use_new_api = True
        except ImportError:
            try:
                # Fallback to old package (deprecated)
                import google.generativeai as genai_old
                genai_old.configure(api_key=self.api_key)
                self.client = genai_old.GenerativeModel(self.model)
                self._use_new_api = False
            except Exception as e:
                print(f"Gemini init error: {e}")
    
    def _build_prompt(self, question: str, context: InterviewContext, history: list) -> str:
        system = """You are an expert interview coach providing real-time assistance.

RULES:
1. Provide CLEAR, CONCISE answers (30-60 seconds when spoken)
2. Use STAR method for behavioral questions
3. Be technically accurate with examples
4. Be confident and direct

FORMAT:
- Lead with KEY POINT
- Support with examples
- Strong closing
- Use **bold** for emphasis"""

        if context.to_prompt():
            system += f"\n\nCONTEXT:\n{context.to_prompt()}"
        
        # Add history
        history_text = ""
        for h in history[-6:]:
            role = "Q" if h['role'] == 'user' else "A"
            history_text += f"{role}: {h['content']}\n"
        
        return f"{system}\n\nPrevious conversation:\n{history_text}\n\nNew Question: {question}\n\nProvide a professional answer:"
    
    def get_answer(self, question: str, context: InterviewContext, history: list) -> str:
        if not self.client:
            return "❌ Gemini client not initialized. Check your API key."
        
        try:
            prompt = self._build_prompt(question, context, history)
            
            if self._use_new_api:
                # New google.genai API
                response = self.client.models.generate_content(
                    model=self.model,
                    contents=prompt
                )
                return response.text
            else:
                # Old deprecated API
                response = self.client.generate_content(prompt)
                return response.text
        except Exception as e:
            return f"❌ Gemini Error: {str(e)}"
    
    def generate_feedback(self, conversation: list, context: InterviewContext) -> str:
        if not self.client:
            return "❌ Gemini client not initialized."
        
        try:
            conv_text = "\n".join([f"{e['speaker']}: {e['content']}" for e in conversation])
            prompt = f"""Analyze this interview and provide detailed feedback:

CONTEXT:
{context.to_prompt()}

CONVERSATION:
{conv_text}

Provide:
1. **Overall Score** (1-10) with justification
2. **Key Strengths**
3. **Areas for Improvement**
4. **Best Moment**
5. **Weakest Moment**
6. **Recommendations**

Use markdown formatting."""

            if self._use_new_api:
                response = self.client.models.generate_content(
                    model=self.model,
                    contents=prompt
                )
                return response.text
            else:
                response = self.client.generate_content(prompt)
                return response.text
        except Exception as e:
            return f"❌ Error: {str(e)}"


# ══════════════════════════════════════════════════════════════════════════════
# SPEECH & AUDIO
# ══════════════════════════════════════════════════════════════════════════════

class SpeechRecognizer:
    """OpenAI Whisper-based speech recognition."""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.client = None
        try:
            from openai import OpenAI
            self.client = OpenAI(api_key=api_key)
        except Exception:
            pass
    
    def transcribe(self, audio_bytes: bytes) -> Optional[str]:
        if not self.client:
            return None
        try:
            wav_buffer = io.BytesIO()
            with wave.open(wav_buffer, 'wb') as wav_file:
                wav_file.setnchannels(CHANNELS)
                wav_file.setsampwidth(2)
                wav_file.setframerate(SAMPLE_RATE)
                wav_file.writeframes(audio_bytes)
            wav_buffer.seek(0)
            wav_buffer.name = "audio.wav"
            
            response = self.client.audio.transcriptions.create(
                model="whisper-1",
                file=wav_buffer,
                language="en"
            )
            return response.text.strip() if response.text.strip() else None
        except Exception:
            return None


class SystemAudioCapture:
    """WASAPI Loopback audio capture."""
    
    def __init__(self, callback: Callable[[bytes], None]):
        self.callback = callback
        self.running = False
        self.thread = None
        self.device_index = None
        
    def list_devices(self) -> List[Dict]:
        devices = []
        try:
            import pyaudiowpatch as pyaudio
            p = pyaudio.PyAudio()
            wasapi_info = p.get_host_api_info_by_type(pyaudio.paWASAPI)
            
            for i in range(p.get_device_count()):
                dev = p.get_device_info_by_index(i)
                if dev.get('hostApi') == wasapi_info['index']:
                    if dev.get('isLoopbackDevice', False) or dev.get('maxOutputChannels', 0) > 0:
                        devices.append({
                            'index': i,
                            'name': dev['name'],
                            'is_loopback': dev.get('isLoopbackDevice', False),
                            'sample_rate': int(dev.get('defaultSampleRate', 44100))
                        })
            p.terminate()
        except:
            try:
                import sounddevice as sd
                for i, d in enumerate(sd.query_devices()):
                    if d['max_input_channels'] > 0:
                        devices.append({
                            'index': i,
                            'name': d['name'],
                            'is_loopback': 'loopback' in d['name'].lower(),
                            'sample_rate': int(d['default_samplerate'])
                        })
            except:
                pass
        return devices
    
    def set_device(self, index: int):
        self.device_index = index
    
    def start(self):
        self.running = True
        self.thread = threading.Thread(target=self._capture_loop, daemon=True)
        self.thread.start()
    
    def stop(self):
        self.running = False
    
    def _capture_loop(self):
        try:
            import pyaudiowpatch as pyaudio
            import numpy as np
            
            p = pyaudio.PyAudio()
            
            if self.device_index is None:
                wasapi_info = p.get_host_api_info_by_type(pyaudio.paWASAPI)
                default_speakers = p.get_device_info_by_index(wasapi_info['defaultOutputDevice'])
                for i in range(p.get_device_count()):
                    dev = p.get_device_info_by_index(i)
                    if dev.get('isLoopbackDevice') and default_speakers['name'] in dev['name']:
                        self.device_index = i
                        break
            
            if self.device_index is None:
                p.terminate()
                return
            
            device_info = p.get_device_info_by_index(self.device_index)
            channels = min(device_info.get('maxInputChannels', 2) or 2, 2)
            sample_rate = int(device_info.get('defaultSampleRate', 44100))
            
            stream = p.open(
                format=pyaudio.paInt16,
                channels=channels,
                rate=sample_rate,
                input=True,
                input_device_index=self.device_index,
                frames_per_buffer=1024
            )
            
            buffer = []
            frames_needed = int(sample_rate * CHUNK_DURATION)
            
            while self.running:
                try:
                    data = stream.read(1024, exception_on_overflow=False)
                    buffer.append(data)
                    
                    total = sum(len(d) for d in buffer) // (2 * channels)
                    if total >= frames_needed:
                        audio = b''.join(buffer)
                        buffer.clear()
                        
                        if channels == 2:
                            arr = np.frombuffer(audio, dtype=np.int16)
                            arr = arr.reshape(-1, 2).mean(axis=1).astype(np.int16)
                            audio = arr.tobytes()
                        
                        if sample_rate != SAMPLE_RATE:
                            arr = np.frombuffer(audio, dtype=np.int16)
                            new_len = int(len(arr) * SAMPLE_RATE / sample_rate)
                            indices = np.linspace(0, len(arr) - 1, new_len).astype(int)
                            arr = arr[indices]
                            audio = arr.tobytes()
                        
                        if len(audio) > 1000:
                            self.callback(audio)
                except:
                    time.sleep(0.1)
            
            stream.stop_stream()
            stream.close()
            p.terminate()
        except ImportError:
            self._fallback_capture()
        except Exception as e:
            print(f"Audio error: {e}")
    
    def _fallback_capture(self):
        try:
            import sounddevice as sd
            import numpy as np
            
            buffer = []
            
            def callback(indata, frames, time_info, status):
                if self.running:
                    buffer.append(indata.copy())
            
            with sd.InputStream(device=self.device_index, samplerate=SAMPLE_RATE,
                              channels=CHANNELS, dtype='int16', callback=callback):
                while self.running:
                    time.sleep(CHUNK_DURATION)
                    if buffer:
                        audio = np.concatenate(buffer).tobytes()
                        buffer.clear()
                        if len(audio) > 1000:
                            self.callback(audio)
        except Exception as e:
            print(f"Fallback audio error: {e}")


# ══════════════════════════════════════════════════════════════════════════════
# CONVERSATION LOGGER
# ══════════════════════════════════════════════════════════════════════════════

class ConversationLogger:
    def __init__(self):
        self.session_id = None
        self.entries = []
        self.context = None
    
    def start_session(self, context: InterviewContext):
        self.context = context
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.session_id = f"{context.get_filename_prefix()}_{timestamp}"
        self.entries = []
    
    def log(self, speaker: str, content: str):
        self.entries.append({
            'timestamp': datetime.now().isoformat(),
            'speaker': speaker,
            'content': content
        })
        self._auto_save()
    
    def _auto_save(self):
        if not self.session_id:
            return
        filepath = LOGS_DIR / f"{self.session_id}.json"
        try:
            data = {
                'session_id': self.session_id,
                'context': asdict(self.context) if self.context else {},
                'conversation': self.entries
            }
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except:
            pass
    
    def save_final(self, feedback: str = None):
        if not self.session_id:
            return
        filepath = LOGS_DIR / f"{self.session_id}.json"
        try:
            data = {
                'session_id': self.session_id,
                'context': asdict(self.context) if self.context else {},
                'conversation': self.entries,
                'feedback': feedback
            }
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except:
            pass
    
    def list_sessions(self) -> List[Dict]:
        sessions = []
        for f in LOGS_DIR.glob("*.json"):
            try:
                with open(f, 'r') as file:
                    data = json.load(file)
                    sessions.append({
                        'id': data.get('session_id', f.stem),
                        'file': f.name,
                        'context': data.get('context', {})
                    })
            except:
                pass
        return sorted(sessions, key=lambda x: x['id'], reverse=True)
    
    def load_session(self, session_id: str) -> Optional[Dict]:
        filepath = LOGS_DIR / f"{session_id}.json"
        if filepath.exists():
            with open(filepath, 'r') as f:
                return json.load(f)
        return None


# ══════════════════════════════════════════════════════════════════════════════
# STEALTH MODE
# ══════════════════════════════════════════════════════════════════════════════

class WindowsStealth:
    def __init__(self):
        self.is_hidden = False
    
    def apply(self, window):
        try:
            window.update()
            for method in [
                lambda: ctypes.windll.user32.GetParent(window.winfo_id()),
                lambda: window.winfo_id(),
                lambda: ctypes.windll.user32.GetAncestor(window.winfo_id(), 2)
            ]:
                try:
                    hwnd = method()
                    if hwnd and ctypes.windll.user32.SetWindowDisplayAffinity(hwnd, WDA_EXCLUDEFROMCAPTURE):
                        self.is_hidden = True
                        return True
                except:
                    pass
        except:
            pass
        return False


# ══════════════════════════════════════════════════════════════════════════════
# PROFESSIONAL CHAT WIDGET
# ══════════════════════════════════════════════════════════════════════════════

class ProChatWidget(tk.Frame):
    """Professional chat widget with message bubbles."""
    
    def __init__(self, parent, theme: dict, **kwargs):
        super().__init__(parent, **kwargs)
        self.theme = theme
        self.configure(bg=theme['bg_tertiary'])
        
        # Canvas + Scrollbar
        self.canvas = tk.Canvas(self, bg=theme['bg_tertiary'], highlightthickness=0, bd=0)
        self.scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.inner_frame = tk.Frame(self.canvas, bg=theme['bg_tertiary'])
        
        self.inner_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas_window = self.canvas.create_window((0, 0), window=self.inner_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.bind('<Configure>', lambda e: self.canvas.itemconfig(self.canvas_window, width=e.width))
        self.bind_all("<MouseWheel>", lambda e: self.canvas.yview_scroll(int(-1*(e.delta/120)), "units"))
        
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        
        self.messages = []
    
    def update_theme(self, theme: dict):
        self.theme = theme
        self.configure(bg=theme['bg_tertiary'])
        self.canvas.configure(bg=theme['bg_tertiary'])
        self.inner_frame.configure(bg=theme['bg_tertiary'])
    
    def add_message(self, sender: str, content: str, msg_type: str = "system"):
        """Add a message bubble."""
        # Container
        container = tk.Frame(self.inner_frame, bg=self.theme['bg_tertiary'], pady=8)
        container.pack(fill='x', padx=15)
        
        # Style based on type
        styles = {
            "question": (self.theme['accent_danger'], self.theme['bg_card'], "🎤", "Interviewer"),
            "answer": (self.theme['accent_success'], self.theme['bg_secondary'], "🤖", "AI Assistant"),
            "user": (self.theme['accent_primary'], self.theme['bg_card'], "✍️", "You"),
            "system": (self.theme['text_muted'], self.theme['bg_tertiary'], "ℹ️", "System"),
        }
        
        accent, bg, icon, label = styles.get(msg_type, styles["system"])
        
        # Header
        header = tk.Frame(container, bg=self.theme['bg_tertiary'])
        header.pack(fill='x', anchor='w')
        
        tk.Label(header, text=f"{icon} {sender or label}", font=('Segoe UI', 10, 'bold'),
                fg=accent, bg=self.theme['bg_tertiary']).pack(side='left')
        tk.Label(header, text=datetime.now().strftime("%H:%M"), font=('Segoe UI', 8),
                fg=self.theme['text_muted'], bg=self.theme['bg_tertiary']).pack(side='right')
        
        # Message bubble
        bubble = tk.Frame(container, bg=bg, padx=15, pady=10)
        bubble.pack(fill='x', anchor='w', pady=(4, 0))
        
        # Add left accent bar
        accent_bar = tk.Frame(bubble, bg=accent, width=3)
        accent_bar.pack(side='left', fill='y', padx=(0, 10))
        
        # Content
        self._render_content(bubble, content)
        
        self.messages.append(container)
        self.canvas.update_idletasks()
        self.canvas.yview_moveto(1.0)
    
    def _render_content(self, parent, text: str):
        """Render markdown content with proper formatting."""
        content_frame = tk.Frame(parent, bg=parent['bg'])
        content_frame.pack(side='left', fill='both', expand=True)
        
        # Process code blocks first (``` ... ```)
        text = self._process_code_blocks(text)
        
        lines = text.split('\n')
        in_code_block = False
        code_lines = []
        
        for line in lines:
            # Check for code block markers
            if line.strip().startswith('~~~CODE_BLOCK~~~'):
                in_code_block = True
                code_lines = []
                continue
            elif line.strip().startswith('~~~END_CODE~~~'):
                in_code_block = False
                if code_lines:
                    self._render_code_block(content_frame, '\n'.join(code_lines), parent['bg'])
                continue
            
            if in_code_block:
                code_lines.append(line)
                continue
            
            # Empty line
            if not line.strip():
                tk.Frame(content_frame, height=6, bg=parent['bg']).pack()
                continue
            
            # Horizontal rule
            if line.strip() in ('---', '***', '___'):
                hr = tk.Frame(content_frame, height=2, bg=self.theme['border_color'])
                hr.pack(fill='x', pady=8, padx=20)
                continue
            
            # Headers
            if line.startswith('#### '):
                self._render_header(content_frame, line[5:], 10, parent['bg'])
            elif line.startswith('### '):
                self._render_header(content_frame, line[4:], 11, parent['bg'])
            elif line.startswith('## '):
                self._render_header(content_frame, line[3:], 12, parent['bg'])
            elif line.startswith('# '):
                self._render_header(content_frame, line[2:], 13, parent['bg'])
            
            # Blockquote
            elif line.strip().startswith('>'):
                self._render_blockquote(content_frame, line.strip()[1:].strip(), parent['bg'])
            
            # Bullet points
            elif re.match(r'^[\s]*[-*•]\s', line):
                indent = len(line) - len(line.lstrip())
                bullet_text = re.sub(r'^[\s]*[-*•]\s', '', line)
                self._render_bullet(content_frame, bullet_text, indent, parent['bg'])
            
            # Numbered lists
            elif re.match(r'^[\s]*\d+\.\s', line):
                indent = len(line) - len(line.lstrip())
                num_match = re.match(r'^[\s]*(\d+)\.\s(.*)$', line)
                if num_match:
                    num, text_content = num_match.groups()
                    self._render_numbered(content_frame, num, text_content, indent, parent['bg'])
            
            # Normal text with inline formatting
            else:
                self._render_text(content_frame, line, parent['bg'])
    
    def _process_code_blocks(self, text: str) -> str:
        """Replace code blocks with markers for special handling."""
        # Handle ``` code blocks
        pattern = r'```[\w]*\n?(.*?)```'
        
        def replace_code(match):
            code = match.group(1).strip()
            return f'\n~~~CODE_BLOCK~~~\n{code}\n~~~END_CODE~~~\n'
        
        return re.sub(pattern, replace_code, text, flags=re.DOTALL)
    
    def _render_header(self, parent, text: str, size: int, bg: str):
        """Render a header with proper styling."""
        colors = {13: self.theme['accent_danger'], 12: self.theme['accent_success'],
                  11: self.theme['accent_primary'], 10: self.theme['accent_warning']}
        color = colors.get(size, self.theme['text_primary'])
        
        frame = tk.Frame(parent, bg=bg)
        frame.pack(fill='x', pady=(8, 4))
        
        # Clean inline markdown
        text = self._clean_inline_markdown(text)
        
        tk.Label(frame, text=text, font=('Segoe UI', size, 'bold'), fg=color, bg=bg,
                anchor='w', justify='left', wraplength=680).pack(fill='x')
    
    def _render_code_block(self, parent, code: str, bg: str):
        """Render a code block with monospace font and background."""
        code_frame = tk.Frame(parent, bg='#1e1e1e', padx=12, pady=10)
        code_frame.pack(fill='x', pady=6, padx=10)
        
        # Add code label
        code_label = tk.Label(code_frame, text=code, font=('Consolas', 10), fg='#d4d4d4',
                             bg='#1e1e1e', anchor='w', justify='left', wraplength=650)
        code_label.pack(fill='x')
    
    def _render_blockquote(self, parent, text: str, bg: str):
        """Render a blockquote with left border."""
        quote_frame = tk.Frame(parent, bg=bg)
        quote_frame.pack(fill='x', pady=4, padx=10)
        
        # Left border
        border = tk.Frame(quote_frame, bg=self.theme['accent_primary'], width=3)
        border.pack(side='left', fill='y')
        
        # Quote text
        text = self._clean_inline_markdown(text)
        tk.Label(quote_frame, text=text, font=('Segoe UI', 10, 'italic'),
                fg=self.theme['text_secondary'], bg=bg, anchor='w', justify='left',
                wraplength=650, padx=10).pack(fill='x')
    
    def _render_bullet(self, parent, text: str, indent: int, bg: str):
        """Render a bullet point."""
        bullet_frame = tk.Frame(parent, bg=bg)
        bullet_frame.pack(fill='x', anchor='w')
        
        # Calculate padding based on indent
        pad_left = 20 + (indent * 15)
        
        # Bullet symbol
        tk.Label(bullet_frame, text="•", font=('Segoe UI', 11), fg=self.theme['accent_primary'],
                bg=bg, width=2).pack(side='left', padx=(pad_left, 0))
        
        # Text with inline formatting
        text = self._clean_inline_markdown(text)
        tk.Label(bullet_frame, text=text, font=('Segoe UI', 11), fg=self.theme['text_primary'],
                bg=bg, anchor='w', justify='left', wraplength=620).pack(side='left', fill='x')
    
    def _render_numbered(self, parent, num: str, text: str, indent: int, bg: str):
        """Render a numbered list item."""
        num_frame = tk.Frame(parent, bg=bg)
        num_frame.pack(fill='x', anchor='w')
        
        pad_left = 15 + (indent * 15)
        
        # Number
        tk.Label(num_frame, text=f"{num}.", font=('Segoe UI', 11, 'bold'),
                fg=self.theme['accent_success'], bg=bg, width=3).pack(side='left', padx=(pad_left, 0))
        
        # Text
        text = self._clean_inline_markdown(text)
        tk.Label(num_frame, text=text, font=('Segoe UI', 11), fg=self.theme['text_primary'],
                bg=bg, anchor='w', justify='left', wraplength=620).pack(side='left', fill='x')
    
    def _render_text(self, parent, text: str, bg: str):
        """Render normal text with inline formatting."""
        text = self._clean_inline_markdown(text)
        
        tk.Label(parent, text=text, font=('Segoe UI', 11), fg=self.theme['text_primary'],
                bg=bg, anchor='w', justify='left', wraplength=680).pack(fill='x', pady=1)
    
    def _clean_inline_markdown(self, text: str) -> str:
        """Clean inline markdown formatting."""
        # Bold + Italic (***text*** or ___text___)
        text = re.sub(r'\*\*\*(.+?)\*\*\*', r'⟨\1⟩', text)
        text = re.sub(r'___(.+?)___', r'⟨\1⟩', text)
        
        # Bold (**text** or __text__)
        text = re.sub(r'\*\*(.+?)\*\*', r'★ \1', text)
        text = re.sub(r'__(.+?)__', r'★ \1', text)
        
        # Italic (*text* or _text_)
        text = re.sub(r'\*([^*]+?)\*', r'〈\1〉', text)
        text = re.sub(r'(?<!\w)_([^_]+?)_(?!\w)', r'〈\1〉', text)
        
        # Inline code (`code`)
        text = re.sub(r'`([^`]+?)`', r'[\1]', text)
        
        # Links [text](url) - just show text
        text = re.sub(r'\[([^\]]+?)\]\([^)]+?\)', r'\1', text)
        
        # Strikethrough ~~text~~
        text = re.sub(r'~~(.+?)~~', r'(\1)', text)
        
        return text
    
    def _label(self, parent, text, fg, size, weight, bg):
        tk.Label(parent, text=text, font=('Segoe UI', size, weight), fg=fg, bg=bg,
                anchor='w', justify='left', wraplength=700).pack(fill='x', anchor='w')
    
    def clear(self):
        for m in self.messages:
            m.destroy()
        self.messages = []
    
    def add_system(self, msg: str):
        self.add_message("", msg, "system")


# ══════════════════════════════════════════════════════════════════════════════
# MAIN APPLICATION
# ══════════════════════════════════════════════════════════════════════════════

class StealthInterviewPro:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Cheat All Lala - Pranay M")
        self.root.geometry("1100x850")
        self.root.minsize(900, 700)
        
        # Set custom icon if 1.ico exists, otherwise default Tkinter icon shows
        self._set_icon()
        
        # Initialize
        self.config = ConfigManager()
        self.theme = self.config.theme
        self.stealth = WindowsStealth()
        self.logger = ConversationLogger()
        self.context = InterviewContext()
        
        # AI
        self.provider: Optional[AIProvider] = None
        self.speech: Optional[SpeechRecognizer] = None
        self.audio: Optional[SystemAudioCapture] = None
        self.history = []
        
        # State
        self.listening = False
        self.auto_answer = True
        self.last_question = ""
        
        # Build UI
        self._apply_theme()
        self._create_ui()
        self._setup_stealth()
        self._setup_hotkeys()
        self._init_ai()
        
        # Show setup if needed
        if not self.config.get_openai_key() and not self.config.get('gemini_key'):
            self.root.after(500, self._show_api_setup)
        else:
            self.root.after(500, self._show_interview_setup)
    
    def _set_icon(self):
        """Use exe icon if running as exe, otherwise no icon override."""
        import sys
        import os
        
        try:
            # Check if running as compiled exe (PyInstaller/auto-py-to-exe)
            if getattr(sys, 'frozen', False):
                # Running as exe - get the exe path
                exe_path = sys.executable
                self.root.iconbitmap(exe_path)
                self._exe_icon_path = exe_path
            else:
                # Running as script - check for 1.ico in same folder
                script_dir = os.path.dirname(os.path.abspath(__file__))
                ico_path = os.path.join(script_dir, "1.ico")
                if os.path.exists(ico_path):
                    self.root.iconbitmap(ico_path)
                    self._exe_icon_path = ico_path
                elif os.path.exists("1.ico"):
                    self.root.iconbitmap("1.ico")
                    self._exe_icon_path = "1.ico"
                else:
                    self._exe_icon_path = None
        except:
            self._exe_icon_path = None
    
    def _apply_icon_to_dialog(self, dialog):
        """Apply same icon to popup dialogs."""
        try:
            if hasattr(self, '_exe_icon_path') and self._exe_icon_path:
                dialog.iconbitmap(self._exe_icon_path)
        except:
            pass
    
    def _apply_theme(self):
        self.root.configure(bg=self.theme['bg_primary'])
        self.root.attributes('-alpha', self.theme.get('opacity', 0.95))
        
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure styles
        style.configure('Pro.TFrame', background=self.theme['bg_primary'])
        style.configure('Card.TFrame', background=self.theme['bg_card'])
        style.configure('Pro.TLabel', background=self.theme['bg_primary'], 
                       foreground=self.theme['text_primary'], font=('Segoe UI', 10))
        style.configure('Title.TLabel', background=self.theme['bg_primary'],
                       foreground=self.theme['accent_primary'], font=('Segoe UI', 16, 'bold'))
        style.configure('Subtitle.TLabel', background=self.theme['bg_primary'],
                       foreground=self.theme['text_secondary'], font=('Segoe UI', 10))
        style.configure('Status.TLabel', background=self.theme['bg_secondary'],
                       foreground=self.theme['accent_success'], font=('Segoe UI', 9, 'bold'))
        
        # Buttons
        style.configure('Pro.TButton', font=('Segoe UI', 10), padding=(15, 8))
        style.configure('Primary.TButton', font=('Segoe UI', 10, 'bold'), padding=(15, 8))
        style.configure('Danger.TButton', font=('Segoe UI', 10), padding=(15, 8))
        
        style.map('Pro.TButton',
                 background=[('active', self.theme['bg_tertiary']), ('!active', self.theme['bg_secondary'])],
                 foreground=[('active', self.theme['text_primary']), ('!active', self.theme['text_primary'])])
    
    def _create_ui(self):
        # Main container
        main = ttk.Frame(self.root, style='Pro.TFrame')
        main.pack(fill='both', expand=True, padx=20, pady=15)
        
        # ═══════════════════ HEADER ═══════════════════
        header = ttk.Frame(main, style='Pro.TFrame')
        header.pack(fill='x', pady=(0, 15))
        
        # Title section
        title_frame = ttk.Frame(header, style='Pro.TFrame')
        title_frame.pack(side='left')
        
        ttk.Label(title_frame, text="🎯 Cheat All Lala - Pranay M", style='Title.TLabel').pack(anchor='w')
        self.model_label = ttk.Label(title_frame, 
            text=f"Model: {self.config.get('provider')} / {self.config.get('model')}", 
            style='Subtitle.TLabel')
        self.model_label.pack(anchor='w')
        
        # Status indicators
        status_frame = ttk.Frame(header, style='Pro.TFrame')
        status_frame.pack(side='right')
        
        self.status_stealth = self._status_badge(status_frame, "🔒 STEALTH", self.theme['accent_success'])
        self.status_listen = self._status_badge(status_frame, "🔇 AUDIO OFF", self.theme['text_muted'])
        self.status_auto = self._status_badge(status_frame, "🤖 AUTO ON", self.theme['accent_primary'])
        
        # ═══════════════════ CONTEXT BAR ═══════════════════
        context_bar = tk.Frame(main, bg=self.theme['bg_secondary'], padx=15, pady=10)
        context_bar.pack(fill='x', pady=(0, 15))
        
        self.context_label = tk.Label(context_bar, 
            text="No interview configured • Click Setup to begin",
            font=('Segoe UI', 11), fg=self.theme['text_secondary'], bg=self.theme['bg_secondary'])
        self.context_label.pack(side='left')
        
        ttk.Button(context_bar, text="⚙️ Setup Interview", style='Pro.TButton',
                  command=self._show_interview_setup).pack(side='right')
        
        # ═══════════════════ CHAT AREA ═══════════════════
        chat_container = tk.Frame(main, bg=self.theme['border_color'], padx=1, pady=1)
        chat_container.pack(fill='both', expand=True, pady=(0, 15))
        
        self.chat = ProChatWidget(chat_container, self.theme)
        self.chat.pack(fill='both', expand=True)
        
        # ═══════════════════ INPUT BAR ═══════════════════
        input_frame = tk.Frame(main, bg=self.theme['bg_secondary'], padx=15, pady=12)
        input_frame.pack(fill='x', pady=(0, 15))
        
        tk.Label(input_frame, text="💬", font=('Segoe UI', 14), 
                fg=self.theme['accent_primary'], bg=self.theme['bg_secondary']).pack(side='left')
        
        self.input_var = tk.StringVar()
        self.input_entry = tk.Entry(input_frame, textvariable=self.input_var,
            font=('Segoe UI', 12), bg=self.theme['bg_tertiary'], fg=self.theme['text_primary'],
            insertbackground=self.theme['text_primary'], relief='flat', bd=0)
        self.input_entry.pack(side='left', fill='x', expand=True, padx=15, ipady=8)
        self.input_entry.bind('<Return>', self._on_submit)
        
        ttk.Button(input_frame, text="Send →", style='Primary.TButton',
                  command=self._on_submit).pack(side='right')
        
        # ═══════════════════ CONTROL BAR ═══════════════════
        controls = ttk.Frame(main, style='Pro.TFrame')
        controls.pack(fill='x')
        
        # Left controls
        left = ttk.Frame(controls, style='Pro.TFrame')
        left.pack(side='left')
        
        self.btn_listen = ttk.Button(left, text="🎧 Listen", style='Pro.TButton', command=self._toggle_listen)
        self.btn_listen.pack(side='left', padx=(0, 8))
        
        self.btn_auto = ttk.Button(left, text="🤖 Auto: ON", style='Pro.TButton', command=self._toggle_auto)
        self.btn_auto.pack(side='left', padx=(0, 8))
        
        ttk.Button(left, text="💬 Answer", style='Pro.TButton', command=self._answer_last).pack(side='left', padx=(0, 8))
        ttk.Button(left, text="📌 Pin", style='Pro.TButton', 
                  command=lambda: self.root.attributes('-topmost', True)).pack(side='left')
        
        # Right controls
        right = ttk.Frame(controls, style='Pro.TFrame')
        right.pack(side='right')
        
        ttk.Button(right, text="📊 Feedback", style='Pro.TButton', command=self._generate_feedback).pack(side='left', padx=(8, 0))
        ttk.Button(right, text="📜 History", style='Pro.TButton', command=self._show_history).pack(side='left', padx=(8, 0))
        ttk.Button(right, text="🔊 Audio", style='Pro.TButton', command=self._show_devices).pack(side='left', padx=(8, 0))
        ttk.Button(right, text="🎨 Theme", style='Pro.TButton', command=self._show_theme).pack(side='left', padx=(8, 0))
        ttk.Button(right, text="🔑 API", style='Pro.TButton', command=self._show_api_setup).pack(side='left', padx=(8, 0))
        ttk.Button(right, text="🗑️", style='Pro.TButton', command=self._clear_chat).pack(side='left', padx=(8, 0))
    
    def _status_badge(self, parent, text, color):
        frame = tk.Frame(parent, bg=self.theme['bg_secondary'], padx=10, pady=5)
        frame.pack(side='left', padx=3)
        label = tk.Label(frame, text=text, font=('Segoe UI', 9, 'bold'), fg=color, bg=self.theme['bg_secondary'])
        label.pack()
        return (frame, label)
    
    def _setup_stealth(self):
        for delay in [10, 100, 500]:
            self.root.after(delay, lambda: self.stealth.apply(self.root))
    
    def _setup_hotkeys(self):
        try:
            import keyboard
            keyboard.add_hotkey('ctrl+shift+l', lambda: self.root.after(0, self._toggle_listen))
            keyboard.add_hotkey('ctrl+shift+a', lambda: self.root.after(0, self._toggle_auto))
            keyboard.add_hotkey('ctrl+shift+space', lambda: self.root.after(0, self._answer_last))
        except:
            pass
    
    def _init_ai(self):
        provider = self.config.get('provider', 'OpenAI')
        model = self.config.get('model', 'gpt-4o')
        
        # Reset
        self.provider = None
        self.speech = None
        
        # Get OpenAI key (supports legacy api_key too)
        openai_key = self.config.get_openai_key()
        gemini_key = self.config.get('gemini_key', '')
        
        if provider == 'OpenAI':
            if openai_key:
                self.provider = OpenAIProvider(openai_key, model)
                self.speech = SpeechRecognizer(openai_key)
                self.audio = SystemAudioCapture(self._on_audio)
                self.chat.add_system(f"✅ Connected to OpenAI ({model})")
            else:
                self.chat.add_system("⚠️ OpenAI API key not set. Click 🔑 API to configure.")
                
        elif provider == 'Gemini':
            if gemini_key:
                self.provider = GeminiProvider(gemini_key, model)
                # Use OpenAI key for speech if available
                if openai_key:
                    self.speech = SpeechRecognizer(openai_key)
                self.audio = SystemAudioCapture(self._on_audio)
                self.chat.add_system(f"✅ Connected to Gemini ({model})")
                if not openai_key:
                    self.chat.add_system("ℹ️ Add OpenAI key for speech recognition")
            else:
                self.chat.add_system("⚠️ Gemini API key not set. Click 🔑 API to configure.")
        
        self.model_label.config(text=f"Model: {provider} / {model}")
    
    def _show_api_setup(self):
        # Reset API entries dict for this dialog
        self._api_entries = {}
        
        dialog = tk.Toplevel(self.root)
        dialog.title("🔑 API Configuration")
        dialog.geometry("550x600")
        dialog.configure(bg=self.theme['bg_primary'])
        dialog.transient(self.root)
        dialog.grab_set()
        self._apply_icon_to_dialog(dialog)
        self.root.after(50, lambda: self.stealth.apply(dialog))
        
        # Title
        tk.Label(dialog, text="🔑 API Configuration", font=('Segoe UI', 16, 'bold'),
                fg=self.theme['accent_primary'], bg=self.theme['bg_primary']).pack(pady=20)
        
        main = tk.Frame(dialog, bg=self.theme['bg_primary'])
        main.pack(fill='both', expand=True, padx=30)
        
        # OpenAI Section
        self._api_section(main, "OpenAI", "openai_key", 
            "For GPT-4o, GPT-4, GPT-3.5 + Speech Recognition",
            "Get key: platform.openai.com")
        
        # Gemini Section
        self._api_section(main, "Google Gemini", "gemini_key",
            "For Gemini Pro, Gemini Flash",
            "Get key: aistudio.google.com")
        
        # Model Selection
        model_frame = tk.LabelFrame(main, text="Model Selection", font=('Segoe UI', 10, 'bold'),
            fg=self.theme['text_primary'], bg=self.theme['bg_secondary'], padx=15, pady=10)
        model_frame.pack(fill='x', pady=15)
        
        # Provider
        tk.Label(model_frame, text="Provider:", font=('Segoe UI', 10),
                fg=self.theme['text_secondary'], bg=self.theme['bg_secondary']).pack(anchor='w')
        
        provider_var = tk.StringVar(value=self.config.get('provider', 'OpenAI'))
        provider_combo = ttk.Combobox(model_frame, textvariable=provider_var,
            values=list(MODELS.keys()), state='readonly', width=30)
        provider_combo.pack(fill='x', pady=(0, 10))
        
        # Model
        tk.Label(model_frame, text="Model:", font=('Segoe UI', 10),
                fg=self.theme['text_secondary'], bg=self.theme['bg_secondary']).pack(anchor='w')
        
        model_var = tk.StringVar(value=self.config.get('model', 'gpt-4o'))
        model_combo = ttk.Combobox(model_frame, textvariable=model_var, state='readonly', width=40)
        model_combo.pack(fill='x')
        
        def update_models(*args):
            provider = provider_var.get()
            models = list(MODELS.get(provider, {}).keys())
            model_combo['values'] = [f"{m} - {MODELS[provider][m]}" for m in models]
            if models:
                model_combo.set(f"{models[0]} - {MODELS[provider][models[0]]}")
        
        provider_combo.bind('<<ComboboxSelected>>', update_models)
        update_models()
        
        # Buttons
        btn_frame = tk.Frame(dialog, bg=self.theme['bg_primary'])
        btn_frame.pack(pady=20)
        
        def test_connection():
            """Test the current API configuration."""
            prov = provider_var.get()
            model_display = model_var.get()
            model_id = model_display.split(' - ')[0] if ' - ' in model_display else model_display
            
            # Get keys from entries
            openai_key = self._api_entries.get('openai_key', tk.StringVar()).get().strip()
            gemini_key = self._api_entries.get('gemini_key', tk.StringVar()).get().strip()
            
            self.chat.add_system(f"🔄 Testing {prov} ({model_id})...")
            
            def run_test():
                try:
                    if prov == 'OpenAI':
                        if not openai_key:
                            self.root.after(0, lambda: self.chat.add_system("❌ OpenAI key is empty"))
                            return
                        from openai import OpenAI
                        client = OpenAI(api_key=openai_key)
                        response = client.chat.completions.create(
                            model=model_id,
                            messages=[{"role": "user", "content": "Say OK"}],
                            max_tokens=10
                        )
                        result = response.choices[0].message.content
                        self.root.after(0, lambda: self.chat.add_system(f"✅ OpenAI works! Response: {result}"))
                    else:
                        if not gemini_key:
                            self.root.after(0, lambda: self.chat.add_system("❌ Gemini key is empty"))
                            return
                        try:
                            from google import genai
                            client = genai.Client(api_key=gemini_key)
                            response = client.models.generate_content(model=model_id, contents="Say OK")
                            self.root.after(0, lambda: self.chat.add_system(f"✅ Gemini works! Response: {response.text[:50]}"))
                        except ImportError:
                            self.root.after(0, lambda: self.chat.add_system("❌ Install: pip install google-genai"))
                except Exception as e:
                    err = str(e)[:100]
                    self.root.after(0, lambda: self.chat.add_system(f"❌ Error: {err}"))
            
            threading.Thread(target=run_test, daemon=True).start()
        
        def save():
            # Save any keys from the entry fields
            if hasattr(self, '_api_entries'):
                for key_name, entry_var in self._api_entries.items():
                    key_value = entry_var.get().strip()
                    if key_value:
                        self.config.set(key_name, key_value)
            
            # Get model ID from display string
            model_display = model_var.get()
            model_id = model_display.split(' - ')[0] if ' - ' in model_display else model_display
            
            self.config.set('provider', provider_var.get())
            self.config.set('model', model_id)
            
            # Reinitialize AI with new settings
            self._init_ai()
            dialog.destroy()
        
        ttk.Button(btn_frame, text="🧪 Test", style='Pro.TButton', command=test_connection).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="✅ Save & Connect", style='Primary.TButton', command=save).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="❌ Cancel", style='Pro.TButton', command=dialog.destroy).pack(side='left', padx=5)
    
    def _api_section(self, parent, title, key_name, desc, link):
        frame = tk.LabelFrame(parent, text=title, font=('Segoe UI', 10, 'bold'),
            fg=self.theme['text_primary'], bg=self.theme['bg_secondary'], padx=15, pady=10)
        frame.pack(fill='x', pady=8)
        
        tk.Label(frame, text=desc, font=('Segoe UI', 9),
                fg=self.theme['text_secondary'], bg=self.theme['bg_secondary']).pack(anchor='w')
        tk.Label(frame, text=link, font=('Segoe UI', 8),
                fg=self.theme['accent_primary'], bg=self.theme['bg_secondary']).pack(anchor='w')
        
        entry_frame = tk.Frame(frame, bg=self.theme['bg_secondary'])
        entry_frame.pack(fill='x', pady=(8, 0))
        
        # Get current key - use get_openai_key for OpenAI
        if key_name == 'openai_key':
            current = self.config.get_openai_key()
        else:
            current = self.config.get(key_name, '') or ''
        
        entry_var = tk.StringVar(value=current)
        entry = tk.Entry(entry_frame, textvariable=entry_var, show='•', width=40,
            font=('Consolas', 10), bg=self.theme['bg_tertiary'], fg=self.theme['text_primary'],
            insertbackground=self.theme['text_primary'])
        entry.pack(side='left', fill='x', expand=True)
        
        # Store entry reference for later
        if not hasattr(self, '_api_entries'):
            self._api_entries = {}
        self._api_entries[key_name] = entry_var
        
        def save_key():
            key = entry_var.get().strip()
            if key:
                self.config.set(key_name, key)
                self.chat.add_system(f"✅ {title} key saved!")
            else:
                self.chat.add_system(f"⚠️ {title} key is empty")
        
        ttk.Button(entry_frame, text="Save", command=save_key).pack(side='right', padx=(8, 0))
    
    def _show_interview_setup(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("⚙️ Interview Setup")
        dialog.geometry("500x500")
        dialog.configure(bg=self.theme['bg_primary'])
        dialog.transient(self.root)
        dialog.grab_set()
        self._apply_icon_to_dialog(dialog)
        self.root.after(50, lambda: self.stealth.apply(dialog))
        
        tk.Label(dialog, text="⚙️ Interview Setup", font=('Segoe UI', 16, 'bold'),
                fg=self.theme['accent_primary'], bg=self.theme['bg_primary']).pack(pady=20)
        
        main = tk.Frame(dialog, bg=self.theme['bg_primary'])
        main.pack(fill='both', expand=True, padx=30)
        
        entries = {}
        fields = [
            ("Company Name", "company_name", "e.g., Google, Amazon"),
            ("Role / Position", "role", "e.g., Senior Software Engineer"),
            ("Interview Type", "interview_type", None),
            ("Key Requirements", "job_description", "Main skills required"),
            ("Your Experience", "your_experience", "Brief background"),
        ]
        
        for label, key, placeholder in fields:
            tk.Label(main, text=label, font=('Segoe UI', 10),
                    fg=self.theme['text_secondary'], bg=self.theme['bg_primary']).pack(anchor='w', pady=(10, 2))
            
            if key == "interview_type":
                var = tk.StringVar(value=self.context.interview_type or "Mixed")
                combo = ttk.Combobox(main, textvariable=var, state='readonly',
                    values=["Technical", "Behavioral", "System Design", "HR", "Mixed"])
                combo.pack(fill='x')
                entries[key] = var
            else:
                entry = tk.Entry(main, font=('Segoe UI', 11),
                    bg=self.theme['bg_tertiary'], fg=self.theme['text_primary'])
                entry.pack(fill='x')
                entry.insert(0, getattr(self.context, key, '') or '')
                entries[key] = entry
        
        def save():
            self.context.company_name = entries['company_name'].get()
            self.context.role = entries['role'].get()
            self.context.interview_type = entries['interview_type'].get()
            self.context.job_description = entries['job_description'].get()
            self.context.your_experience = entries['your_experience'].get()
            
            self.logger.start_session(self.context)
            self.context_label.config(text=f"📋 {self.context.company_name} • {self.context.role} • {self.context.interview_type}")
            self.chat.add_system(f"🎯 Interview configured: {self.context.company_name} - {self.context.role}")
            dialog.destroy()
        
        btn_frame = tk.Frame(dialog, bg=self.theme['bg_primary'])
        btn_frame.pack(pady=20)
        ttk.Button(btn_frame, text="✅ Start Interview", style='Primary.TButton', command=save).pack()
    
    def _show_theme(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("🎨 Theme Settings")
        dialog.geometry("500x600")
        dialog.configure(bg=self.theme['bg_primary'])
        dialog.transient(self.root)
        self._apply_icon_to_dialog(dialog)
        self.root.after(50, lambda: self.stealth.apply(dialog))
        
        tk.Label(dialog, text="🎨 Theme Settings", font=('Segoe UI', 16, 'bold'),
                fg=self.theme['accent_primary'], bg=self.theme['bg_primary']).pack(pady=20)
        
        main = tk.Frame(dialog, bg=self.theme['bg_primary'])
        main.pack(fill='both', expand=True, padx=30)
        
        # Opacity
        opacity_frame = tk.LabelFrame(main, text="Transparency", font=('Segoe UI', 10, 'bold'),
            fg=self.theme['text_primary'], bg=self.theme['bg_secondary'], padx=15, pady=10)
        opacity_frame.pack(fill='x', pady=10)
        
        opacity_var = tk.DoubleVar(value=self.theme.get('opacity', 0.95) * 100)
        opacity_label = tk.Label(opacity_frame, text=f"{int(opacity_var.get())}%",
            font=('Segoe UI', 12, 'bold'), fg=self.theme['accent_primary'], bg=self.theme['bg_secondary'])
        opacity_label.pack()
        
        def on_opacity(val):
            opacity_label.config(text=f"{int(float(val))}%")
            self.root.attributes('-alpha', float(val) / 100)
        
        ttk.Scale(opacity_frame, from_=30, to=100, variable=opacity_var,
                 command=on_opacity).pack(fill='x', pady=5)
        
        # Presets
        preset_frame = tk.LabelFrame(main, text="Preset Themes", font=('Segoe UI', 10, 'bold'),
            fg=self.theme['text_primary'], bg=self.theme['bg_secondary'], padx=15, pady=10)
        preset_frame.pack(fill='x', pady=10)
        
        def apply_preset(name):
            self.theme = PRESET_THEMES[name].copy()
            self.config.theme = self.theme
            self._apply_theme()
            self.chat.update_theme(self.theme)
            self.chat.add_system(f"🎨 Theme applied: {name}")
        
        for name in PRESET_THEMES:
            ttk.Button(preset_frame, text=name, command=lambda n=name: apply_preset(n)).pack(fill='x', pady=2)
        
        # Save
        def save():
            self.theme['opacity'] = opacity_var.get() / 100
            self.config.theme = self.theme
            dialog.destroy()
        
        ttk.Button(dialog, text="✅ Save", style='Primary.TButton', command=save).pack(pady=20)
    
    def _show_devices(self):
        if not self.audio:
            self.audio = SystemAudioCapture(self._on_audio)
        
        devices = self.audio.list_devices()
        
        dialog = tk.Toplevel(self.root)
        dialog.title("🔊 Audio Devices")
        dialog.geometry("550x400")
        dialog.configure(bg=self.theme['bg_primary'])
        dialog.transient(self.root)
        self._apply_icon_to_dialog(dialog)
        self.root.after(50, lambda: self.stealth.apply(dialog))
        
        tk.Label(dialog, text="🔊 System Audio Devices", font=('Segoe UI', 16, 'bold'),
                fg=self.theme['accent_primary'], bg=self.theme['bg_primary']).pack(pady=20)
        tk.Label(dialog, text="Select your speakers/headphones for loopback capture",
                font=('Segoe UI', 10), fg=self.theme['text_secondary'], bg=self.theme['bg_primary']).pack()
        
        listbox = tk.Listbox(dialog, font=('Consolas', 10), bg=self.theme['bg_secondary'],
            fg=self.theme['text_primary'], selectbackground=self.theme['accent_primary'], height=12)
        listbox.pack(fill='both', expand=True, padx=30, pady=15)
        
        for d in devices:
            tag = " ★ LOOPBACK" if d.get('is_loopback') else ""
            listbox.insert('end', f"[{d['index']}] {d['name']}{tag}")
        
        def select():
            sel = listbox.curselection()
            if sel:
                self.audio.set_device(devices[sel[0]]['index'])
                self.chat.add_system(f"✅ Audio: {devices[sel[0]]['name']}")
                dialog.destroy()
        
        ttk.Button(dialog, text="✅ Select", style='Primary.TButton', command=select).pack(pady=15)
    
    def _show_history(self):
        sessions = self.logger.list_sessions()
        if not sessions:
            messagebox.showinfo("History", "No past sessions found")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("📜 Session History")
        dialog.geometry("600x400")
        dialog.configure(bg=self.theme['bg_primary'])
        self._apply_icon_to_dialog(dialog)
        self.root.after(50, lambda: self.stealth.apply(dialog))
        
        listbox = tk.Listbox(dialog, font=('Consolas', 10), bg=self.theme['bg_secondary'],
            fg=self.theme['text_primary'], selectbackground=self.theme['accent_primary'])
        listbox.pack(fill='both', expand=True, padx=20, pady=20)
        
        for s in sessions[:30]:
            ctx = s.get('context', {})
            listbox.insert('end', f"{ctx.get('company_name', '?')} - {ctx.get('role', '?')} ({s['file']})")
        
        def load():
            sel = listbox.curselection()
            if sel:
                data = self.logger.load_session(sessions[sel[0]]['id'])
                if data:
                    for entry in data.get('conversation', [])[-15:]:
                        mtype = "question" if 'interviewer' in entry['speaker'].lower() else "answer"
                        self.chat.add_message(entry['speaker'], entry['content'], mtype)
                dialog.destroy()
        
        ttk.Button(dialog, text="Load Selected", command=load).pack(pady=10)
    
    def _toggle_listen(self):
        if self.listening:
            if self.audio:
                self.audio.stop()
            self.listening = False
            self.status_listen[1].config(text="🔇 AUDIO OFF", fg=self.theme['text_muted'])
            self.btn_listen.config(text="🎧 Listen")
            self.chat.add_system("🔇 Stopped listening")
        else:
            if not self.audio:
                self.audio = SystemAudioCapture(self._on_audio)
            self.audio.start()
            self.listening = True
            self.status_listen[1].config(text="🎧 LISTENING", fg=self.theme['accent_success'])
            self.btn_listen.config(text="🔴 Stop")
            self.chat.add_system("🎧 Listening to system audio...")
    
    def _toggle_auto(self):
        self.auto_answer = not self.auto_answer
        if self.auto_answer:
            self.status_auto[1].config(text="🤖 AUTO ON", fg=self.theme['accent_primary'])
            self.btn_auto.config(text="🤖 Auto: ON")
        else:
            self.status_auto[1].config(text="🤖 AUTO OFF", fg=self.theme['text_muted'])
            self.btn_auto.config(text="🤖 Auto: OFF")
    
    def _on_audio(self, audio_bytes: bytes):
        if not self.speech:
            return
        
        def transcribe():
            text = self.speech.transcribe(audio_bytes)
            if text and len(text) > 5:
                self.root.after(0, lambda: self._on_transcription(text))
        
        threading.Thread(target=transcribe, daemon=True).start()
    
    def _on_transcription(self, text: str):
        is_question = '?' in text or text.lower().startswith((
            'what', 'how', 'why', 'when', 'where', 'who', 'can', 'could',
            'tell', 'explain', 'describe', 'walk', 'give', 'have', 'do', 'did', 'are', 'is'
        ))
        
        if is_question or len(text) > 20:
            self.last_question = text
            self.chat.add_message("Interviewer", text, "question")
            self.logger.log('interviewer', text)
            
            if self.auto_answer and self.provider:
                self._get_answer(text)
    
    def _on_submit(self, event=None):
        text = self.input_var.get().strip()
        if text:
            self.input_var.set("")
            self.last_question = text
            self.chat.add_message("You", text, "user")
            self.logger.log('user', text)
            self._get_answer(text)
    
    def _get_answer(self, question: str):
        if not self.provider:
            self.chat.add_system("❌ No AI provider configured")
            return
        
        self.chat.add_system("⏳ Generating answer...")
        
        def generate():
            answer = self.provider.get_answer(question, self.context, self.history)
            self.history.append({"role": "user", "content": question})
            self.history.append({"role": "assistant", "content": answer})
            self.root.after(0, lambda: self._show_answer(answer))
        
        threading.Thread(target=generate, daemon=True).start()
    
    def _show_answer(self, answer: str):
        self.chat.add_message("AI Assistant", answer, "answer")
        self.logger.log('assistant', answer)
    
    def _answer_last(self):
        if self.last_question:
            self._get_answer(self.last_question)
        else:
            self.chat.add_system("❌ No question to answer")
    
    def _generate_feedback(self):
        if not self.provider or not self.logger.entries:
            self.chat.add_system("❌ No conversation to analyze")
            return
        
        self.chat.add_system("⏳ Generating feedback report...")
        
        def generate():
            feedback = self.provider.generate_feedback(self.logger.entries, self.context)
            self.logger.save_final(feedback)
            self.root.after(0, lambda: self.chat.add_message("📊 Feedback Report", feedback, "answer"))
        
        threading.Thread(target=generate, daemon=True).start()
    
    def _clear_chat(self):
        self.chat.clear()
        self.history = []
        self.chat.add_system("🗑️ Chat cleared")
    
    def run(self):
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
        self.root.mainloop()
    
    def _on_close(self):
        if self.logger.entries:
            self.logger.save_final()
        if self.audio:
            self.audio.stop()
        try:
            import keyboard
            keyboard.unhook_all()
        except:
            pass
        self.root.destroy()


# ══════════════════════════════════════════════════════════════════════════════
# ENTRY POINT
# ══════════════════════════════════════════════════════════════════════════════

def main():
    if sys.platform != 'win32':
        print("⚠️ Windows only - stealth features require Windows 10/11")
    
    # Check dependencies
    missing = []
    try:
        import openai
    except ImportError:
        missing.append('openai')
    
    try:
        import numpy
    except ImportError:
        missing.append('numpy')
    
    has_audio = False
    try:
        import pyaudiowpatch
        has_audio = True
    except ImportError:
        try:
            import sounddevice
            has_audio = True
        except ImportError:
            missing.append('pyaudiowpatch')
    
    if missing:
        print("=" * 50)
        print("MISSING DEPENDENCIES")
        print("=" * 50)
        print(f"\nInstall: pip install {' '.join(missing)}")
        print("\nFor Gemini support: pip install google-genai")
        print("For hotkeys: pip install keyboard")
        input("\nPress Enter to exit...")
        return
    
    app = StealthInterviewPro()
    app.run()


if __name__ == "__main__":
    main()
