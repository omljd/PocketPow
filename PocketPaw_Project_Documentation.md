# 🐾 PocketPaw - Complete Project Documentation

## Table of Contents
1. [Project Overview](#project-overview)
2. [Key Features](#key-features)
3. [Architecture](#architecture)
4. [Installation & Setup](#installation--setup)
5. [Configuration](#configuration)
6. [Agent Backends](#agent-backends)
7. [Communication Channels](#communication-channels)
8. [Tools & Integrations](#tools--integrations)
9. [Security Features](#security-features)
10. [Memory System](#memory-system)
11. [Development Guide](#development-guide)
12. [Project Structure](#project-structure)
13. [Dependencies](#dependencies)
14. [Troubleshooting](#troubleshooting)

---

## Project Overview

**PocketPaw** is a self-hosted AI agent that runs on your local machine, providing privacy-focused AI assistance without cloud dependencies. It's designed as an open-source alternative to commercial AI agents.

### Key Characteristics
- **Local-First**: Runs entirely on your machine
- **Privacy-Focused**: Your data never leaves your device
- **Multi-Platform**: Windows, macOS, Linux support
- **Extensible**: 50+ tools and multiple AI backends
- **Multi-Channel**: Web dashboard, Discord, Slack, WhatsApp, Telegram, and more

### Version Information
- **Current Version**: 0.4.4
- **License**: MIT
- **Python Requirement**: 3.11+
- **Development Status**: Beta (active development)

---

## Key Features

### 🌐 Communication Channels (9+ Options)
- **Web Dashboard**: Primary interface at `http://localhost:8888`
- **Discord**: Full Discord bot integration
- **Slack**: Workspace integration
- **WhatsApp**: Personal WhatsApp support
- **Telegram**: Bot integration
- **Signal**: Secure messaging
- **Matrix**: Decentralized communication
- **Microsoft Teams**: Enterprise integration
- **Google Chat**: Workspace integration

### 🧠 AI Backends (6 Options)
| Backend | Provider | Key Features |
|---------|----------|---------------|
| Claude Agent SDK | Anthropic, Ollama | Default, MCP support |
| OpenAI Agents SDK | OpenAI, Ollama | Advanced agent features |
| Google ADK | Google (Gemini) | Google ecosystem |
| Codex CLI | OpenAI | Command-line interface |
| OpenCode | External server | Remote code execution |
| Copilot SDK | Copilot, OpenAI, Azure | GitHub integration |

### 🛠️ Tools & Capabilities (50+ Tools)
- **Browser Automation**: Web scraping, form filling, navigation
- **Web Search**: Real-time information retrieval
- **Image Generation**: AI-powered image creation
- **Voice & TTS**: Speech-to-text and text-to-speech
- **OCR**: Text extraction from images
- **Research**: Automated research capabilities
- **File Management**: Read, write, organize files
- **System Integration**: Desktop automation, screenshots
- **Communication**: Email, calendar, messaging
- **Entertainment**: Spotify, Reddit integration

### 🔌 Third-Party Integrations
- **Google Suite**: Gmail, Calendar, Drive, Docs
- **Spotify**: Music control and discovery
- **Reddit**: Content analysis and posting
- **MCP Servers**: Model Context Protocol support

---

## Architecture

### System Design
PocketPaw uses an **event-driven message bus architecture** where:
1. **Channels** publish messages to the central bus
2. **Agent Loop** routes messages to configured AI backend
3. **Tools** are executed based on AI decisions
4. **Security layer** validates all operations

### Core Components
```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Channels      │───▶│   Message Bus    │───▶│  Agent Loop     │
│ (Discord, Web)  │    │                  │    │                 │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                                        │
                                                        ▼
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│    Tools        │◀───│   Security       │◀───│  AI Backends    │
│ (Browser, etc)  │    │   Guardian AI    │    │ (Claude, etc)   │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

### Security Architecture
7-layer defense system:
1. **Guardian AI**: Secondary LLM reviews all tool calls
2. **Injection Scanner**: Prevents prompt injection attacks
3. **Tool Policies**: Configurable access controls
4. **Plan Mode**: Human approval for sensitive operations
5. **Audit Log**: Append-only operation logging
6. **Self-Audit Daemon**: Continuous security monitoring
7. **Encryption**: Credentials encrypted at rest

---

## Installation & Setup

### Quick Install Options

#### 1. Desktop Installer (Easiest)
- **Windows**: Download `PocketPaw-Setup.exe` from GitHub releases
- One-click installation with Python included

#### 2. Terminal Installation

**Windows (PowerShell):**
```powershell
pip install pocketpaw
pocketpaw
```

**macOS/Linux:**
```bash
pip install pocketpaw && pocketpaw
```

#### 3. Docker Installation
```bash
git clone https://github.com/pocketpaw/pocketpaw.git && cd pocketpaw
cp .env.example .env
docker compose up -d
```

### First-Time Setup
1. **Start PocketPaw**: Opens dashboard at `http://localhost:8888`
2. **Configure API Keys**: Add AI provider credentials
3. **Connect Channels**: Set up Discord, Slack, etc.
4. **Choose Backend**: Select AI backend (Claude SDK recommended)

---

## Configuration

### Configuration Methods
1. **Web Dashboard**: Settings panel (recommended)
2. **Environment Variables**: `POCKETPAW_` prefixed
3. **Config File**: `~/.pocketpaw/config.json`

### Essential Configuration
```bash
# AI Backend Selection
export POCKETPAW_AGENT_BACKEND="claude_agent_sdk"

# API Keys (encrypted at rest)
export POCKETPAW_ANTHROPIC_API_KEY="sk-ant-..."
export POCKETPAW_OPENAI_API_KEY="sk-..."

# Local AI Option (Free)
export POCKETPAW_LLM_PROVIDER="ollama"
export POCKETPAW_OLLAMA_HOST="http://localhost:11434"
export POCKETPAW_OLLAMA_MODEL="llama3.2"
```

### Configuration Categories
- **AI Settings**: Backend selection, model configuration
- **Channel Settings**: Bot tokens, webhook URLs
- **Security Settings**: Guardian AI, tool policies
- **Memory Settings**: Storage backend, retention
- **Integration Settings**: Third-party service credentials

---

## Agent Backends

### Claude Agent SDK (Default)
**Pros:**
- Native PocketPaw integration
- MCP (Model Context Protocol) support
- Works with Anthropic and Ollama
- Best tool integration

**Setup:**
```bash
export POCKETPAW_AGENT_BACKEND="claude_agent_sdk"
export POCKETPAW_ANTHROPIC_API_KEY="sk-ant-..."
# OR for local AI:
export POCKETPAW_LLM_PROVIDER="ollama"
```

### OpenAI Agents SDK
**Pros:**
- Advanced agent capabilities
- OpenAI ecosystem integration
- Structured conversation handling

**Setup:**
```bash
pip install pocketpaw[openai-agents]
export POCKETPAW_AGENT_BACKEND="openai_agents"
export OPENAI_API_KEY="sk-..."
```

### Google ADK
**Pros:**
- Google Gemini integration
- Google ecosystem compatibility

**Setup:**
```bash
pip install pocketpaw[google-adk]
export POCKETPAW_AGENT_BACKEND="google_adk"
export POCKETPAW_GOOGLE_API_KEY="..."
```

---

## Communication Channels

### Web Dashboard
- **URL**: `http://localhost:8888`
- **Features**: Full UI, file uploads, real-time chat
- **Authentication**: Token-based or localhost access

### Discord Setup
1. Create Discord application at https://discord.com/developers
2. Get bot token
3. Invite bot to server
4. Configure in PocketPaw settings

### Slack Setup
1. Create Slack app at https://api.slack.com/apps
2. Configure bot permissions
3. Get bot token
4. Add to workspace

### WhatsApp Setup
1. Use WhatsApp Business API
2. Configure webhook
3. Set up phone number

---

## Tools & Integrations

### Built-in Tool Categories

#### 🖥️ Desktop & System
- **Screenshot Tool**: Capture screen images
- **File Operations**: Read, write, list files
- **System Info**: Get system status
- **Process Management**: Monitor and control processes

#### 🌐 Web & Browser
- **Browser Automation**: Playwright-based web control
- **Web Search**: Real-time search capabilities
- **URL Extraction**: Extract links from content
- **Web Scraping**: Extract data from websites

#### 📧 Communication
- **Gmail Suite**: Read, send, search emails
- **Calendar Integration**: Schedule management
- **Messaging**: Various platform integrations

#### 🎨 Creative & Media
- **Image Generation**: AI image creation
- **OCR**: Text extraction from images
- **Voice/TTS**: Speech synthesis and recognition
- **Translation**: Multi-language support

#### 🔍 Research & Analysis
- **Research Tool**: Automated research
- **Data Analysis**: Process and analyze data
- **Reddit Integration**: Content analysis
- **Spotify Integration**: Music management

### Tool Configuration
Most tools require specific API keys or permissions:
- **Gmail**: Google Cloud credentials
- **Spotify**: Spotify developer credentials
- **Browser**: Playwright browsers installed
- **OCR**: Tesseract installation

---

## Security Features

### Guardian AI System
A secondary AI model that reviews every tool execution before it runs, preventing:
- Harmful commands
- Data exfiltration attempts
- Unauthorized system changes
- Privacy violations

### Security Controls
- **Tool Policies**: Define which tools can be used
- **Plan Mode**: Require human approval for sensitive operations
- **Audit Logging**: All actions logged immutably
- **Injection Scanning**: Prevent prompt injection attacks
- **Self-Audit**: Continuous security monitoring

### Best Practices
1. **Enable Guardian AI** (default on)
2. **Review tool policies** for your use case
3. **Use plan mode** for sensitive operations
4. **Monitor audit logs** regularly
5. **Keep credentials** encrypted (default behavior)

---

## Memory System

### Memory Types
1. **Long-term Memory**: Persistent facts and information
2. **Session History**: Conversation context
3. **Semantic Memory**: Vector-based similarity search
4. **Skill Memory**: Learned capabilities and patterns

### Memory Backends
- **File-based**: Default, local storage
- **Mem0**: Advanced semantic search
- **Custom**: Extensible memory system

### Memory Configuration
```bash
# Enable semantic memory
pip install pocketpaw[memory]
export POCKETPAW_MEMORY_BACKEND="mem0"
```

---

## Development Guide

### Development Setup
```bash
git clone https://github.com/pocketpaw/pocketpaw.git
cd pocketpaw
uv sync --dev
uv run pocketpaw --dev
```

### Project Structure
```
src/pocketpaw/
├── agents/           # AI backend implementations
├── api/             # REST API endpoints
├── bus/             # Message bus system
├── config.py        # Configuration management
├── dashboard/       # Web dashboard
├── tools/           # Tool implementations
├── security/        # Security systems
├── memory/          # Memory management
├── integrations/    # Third-party integrations
└── channels/        # Communication channels
```

### Adding New Tools
1. Create tool class in `tools/` directory
2. Implement `BaseTool` interface
3. Add to tool registry
4. Update documentation

### Testing
```bash
uv run pytest                # Run all tests
uv run pytest tests/tools/  # Test specific module
uv run ruff check .         # Lint code
uv run ruff format .        # Format code
```

---

## Project Structure

### Core Directories

#### `/src/pocketpaw/agents/`
AI backend implementations:
- `claude_agent_sdk/`
- `openai_agents/`
- `google_adk/`
- `tool_bridge.py` - Tool discovery system

#### `/src/pocketpaw/tools/`
Tool implementations:
- `builtin/` - Core tools (browser, desktop, etc.)
- `screenshot.py` - Screenshot functionality
- `protocol.py` - Tool interface definition

#### `/src/pocketpaw/api/`
REST API endpoints:
- `channels.py` - Channel management
- `sessions.py` - Session handling
- `settings.py` - Configuration API

#### `/src/pocketpaw/dashboard/`
Web dashboard components:
- Frontend files in `/frontend/`
- WebSocket handling
- Authentication system

#### `/src/pocketpaw/security/`
Security implementations:
- `guardian.py` - Guardian AI
- `policies.py` - Tool policies
- `audit.py` - Audit logging

---

## Dependencies

### Core Dependencies
```toml
dependencies = [
    "pydantic>=2.10.0",           # Configuration management
    "httpx>=0.26.0",              # HTTP client
    "openai>=1.60.0",             # OpenAI API
    "anthropic>=0.45.0",          # Anthropic API
    "claude-agent-sdk>=0.1.30",   # Claude SDK
    "fastapi>=0.115.0",           # Web framework
    "uvicorn[standard]>=0.31.1",  # ASGI server
    "cryptography>=42.0",          # Encryption
    "pillow>=10.0.0",             # Image processing
]
```

### Optional Dependencies

#### Agent Backends
- `openai-agents`: OpenAI Agents SDK
- `google-adk`: Google Agent Development Kit
- `copilot-sdk`: GitHub Copilot SDK

#### Communication Channels
- `discord`: Discord integration
- `slack`: Slack integration
- `telegram`: Telegram integration
- `matrix`: Matrix integration

#### Tools & Features
- `browser`: Playwright browser automation
- `desktop`: Desktop automation (pyautogui)
- `memory`: Mem0 semantic memory
- `voice`: ElevenLabs TTS
- `ocr`: Tesseract OCR

#### Installation Commands
```bash
# Install with specific features
pip install pocketpaw[browser,memory,desktop]
pip install pocketpaw[discord,slack,telegram]
pip install pocketpaw[all]  # Everything
```

---

## Troubleshooting

### Common Issues

#### 1. API Key Errors
**Problem**: "API key not found" or quota exceeded
**Solution**: 
- Check environment variables
- Verify API key validity
- Add credits to account
- Consider switching to Ollama (free)

#### 2. Tool Not Working
**Problem**: "Unknown error" or tool not found
**Solution**:
- Check tool is not in excluded list
- Verify dependencies installed
- Check Guardian AI isn't blocking
- Review audit logs

#### 3. Connection Issues
**Problem**: Can't connect to channels
**Solution**:
- Verify bot tokens and permissions
- Check firewall settings
- Ensure webhook URLs are accessible
- Review channel configuration

#### 4. Memory Issues
**Problem**: High memory usage
**Solution**:
- Enable memory compaction
- Clear session history
- Check for memory leaks
- Adjust retention settings

#### 5. Performance Issues
**Problem**: Slow responses
**Solution**:
- Check AI backend performance
- Reduce tool usage
- Optimize prompts
- Consider local AI (Ollama)

### Debug Mode
Enable debug logging:
```bash
export POCKETPAW_LOG_LEVEL="DEBUG"
python -m pocketpaw --debug
```

### Health Check
Check system health:
```bash
curl http://localhost:8888/api/health
```

### Getting Help
- **Documentation**: https://docs.pocketpaw.xyz
- **GitHub Issues**: https://github.com/pocketpaw/pocketpaw/issues
- **Email**: pocketpawai@gmail.com
- **Twitter**: @prakashd88

---

## Quick Reference

### Environment Variables
```bash
# Core Configuration
POCKETPAW_AGENT_BACKEND="claude_agent_sdk"
POCKETPAW_WEB_HOST="localhost"
POCKETPAW_WEB_PORT="8888"

# AI Providers
POCKETPAW_ANTHROPIC_API_KEY="sk-ant-..."
POCKETPAW_OPENAI_API_KEY="sk-..."
POCKETPAW_GOOGLE_API_KEY="..."

# Local AI (Ollama)
POCKETPAW_LLM_PROVIDER="ollama"
POCKETPAW_OLLAMA_HOST="http://localhost:11434"
POCKETPAW_OLLAMA_MODEL="llama3.2"

# Channels
POCKETPAW_TELEGRAM_BOT_TOKEN="..."
POCKETPAW_DISCORD_BOT_TOKEN="..."
POCKETPAW_SLACK_BOT_TOKEN="..."

# Security
POCKETPAW_GUARDIAN_AI="true"
POCKETPAW_PLAN_MODE="false"
```

### Default Ports
- **Web Dashboard**: 8888
- **Ollama**: 11434
- **Health Check**: `/api/health`

### Important Files
- **Config**: `~/.pocketpaw/config.json`
- **Credentials**: `~/.pocketpaw/credentials.enc`
- **Audit Log**: `~/.pocketpaw/audit.log`
- **Memory**: `~/.pocketpaw/memory/`

### Installation Commands
```bash
# Basic install
pip install pocketpaw

# With features
pip install pocketpaw[browser,memory,desktop]

# Development
git clone https://github.com/pocketpaw/pocketpaw.git
cd pocketpaw && uv sync --dev
```

---

## Conclusion

PocketPaw represents a new approach to AI agents - prioritizing privacy, user control, and local-first operation. With its extensive tool ecosystem, multiple AI backends, and comprehensive security features, it provides a powerful alternative to cloud-based AI assistants.

Whether you're a developer looking for an extensible AI platform, a privacy-conscious user wanting local AI processing, or an organization needing secure AI automation, PocketPaw offers the flexibility and control you need.

**Key Takeaways:**
- ✅ **Privacy-first**: Your data stays on your machine
- ✅ **Extensible**: 50+ tools and multiple AI backends
- ✅ **Secure**: 7-layer security architecture
- ✅ **Multi-platform**: Windows, macOS, Linux
- ✅ **Open Source**: MIT license, community-driven

For the latest updates, documentation, and community support, visit https://github.com/pocketpaw/pocketpaw

---

*This documentation covers PocketPaw version 0.4.4. As a beta project, features and APIs may change between versions.*
