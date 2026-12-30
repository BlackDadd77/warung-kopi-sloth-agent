#!/usr/bin/env python3
"""
🦥 WARUNG KOPI SLOTH AGENT
Biar AI jaga sembang, tuan jaga bendang.

Fungsi:
- Baca eksport sembang WhatsApp
- Transkrip nota suara loghat Kedah (Whisper.cpp)
- Ringkaskan menggunakan Llama 3.2 3B (Ollama)
- Hasilkan pantun, ringkasan & nasihat Gajah Putih
"""

class SlothAgent:
    def __init__(self):
        print("🦥 Sloth Agent bangun perlahan-lahan...")

    def baca_sembang(self, chat_file):
        with open(chat_file, 'r', encoding = 'utf-8') as f:
            text = f.read()[-4000:] # ambik 4000 char terakhir ja, slow & steady
        return text

    def ringkaskan(self, teks):
        # tempat untuk panggil Llama/Ollama nanti
        ringkasan = "📜 Pantun ringkasan akan datang nanti..."
        return ringkasan

    def run(self):
        sembang = self.baca_sembang("chat-export.txt")
        hasil = self.ringkaskan(sembang)
        print(hasil)

