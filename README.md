## chattech  
chattech is a hotkey|clipboard|voice bridge for AI agents.  

### Repository  
[`git@github.com:ovwxxwvo/chattech.git`](https://github.com/ovwxxwvo/chattech)  

### Features  
  - Global hotkey to activate the whole workflow  
  - Read content from clipboard  
  - STT: record audio, capture-and-convert stream to a text question  
  - TTS: extract-and-convert plain text to speech, play back audio  
  - Send clipboard content and transcribed question to the AI agent  
  - Extract plain text from the AI agent response  

### Constraints  
  - This project only handles orchestration and bridging. It does NOT implement RAG, STT or TTS models itself.  
  - Prefer components that support command-line or simple API / protocol invocation.  

### Components  
  - AI Agent: OpenCode (current backend and pluggable for future replacement)  
  - Voice service framework: Wyoming voice protocol (defined by OHF)  
  - STT model: faster-whisper (provided by OHF)  
  - TTS model: piper          (provided by OHF)  
  - Planned STT model: SenseVoice (custom wrapped as Wyoming service)  
  - Planned TTS model: CosyVoice  (custom wrapped as Wyoming service)  

### Dependencies  
  - wyoming-faster-whisper: `https://github.com/OHF-Voice/wyoming-faster-whisper`  
  - wyoming-piper: `https://github.com/OHF-Voice/wyoming-piper`  

### Structure  
```bash  
.\  
├── wyoming-faster-whisper/ # STT service  
├── wyoming-piper/          # TTS service  
├── install.sh     # Install Python dependencies from requirements.txt and clone external Wyoming service repositories  
├── config.toml    # Store chattech main configuration  
```  

Actual project files are listed in `CATALOG.md`.  

### Installation  
  Clone the repository, enter the project directory, and run the installation script.  
```bash  
cd chattech && ./install.sh  
```  

### Configuration  
  Project settings including model paths are defined in `config.toml`.  

----  
### 📜 [MIT](LICENSE) License 许可证  
