
🔗 URL Shortening	Uses TinyURL API via pyshorteners — reliable, free, and requires no API key
📱 QR Code Generation	Auto-generates styled QR codes with neon-blue accents on dark backgrounds
📋 One-Click Copy	Native JavaScript clipboard integration with visual feedback
⬇️ Download QR	Export QR codes as PNG files for print or digital sharing
🛡️ Input Validation	Strict URL format validation with friendly error messages
🎨 Dark Theme UI	Sleek charcoal gradient design with electric blue neon accents
⚡ Loading States	Custom spinner animations during API processing
🍞 Toast Notifications	Success feedback when links are generated
🖼️ Preview
plain
┌─────────────────────────────────────────┐
│              🔗 LinkShrink              │
│                                         │
│  Transform long, messy URLs into clean │
│  , shareable links instantly           │
│                                         │
│  ┌─────────────────────────────────┐   │
│  │ https://example.com/very-long...│   │
│  └─────────────────────────────────┘   │
│                                         │
│         [ ⚡ Shorten URL ]              │
│                                         │
│  ┌─────────────────────────────────┐   │
│  │  SHORTENED URL                  │   │
│  │  https://tinyurl.com/abc123     │   │
│  │  [ Copy ] [ Download QR ]        │   │
│  │                                 │   │
│  │       ┌─────────┐              │   │
│  │       │ ▓▓▓▓▓▓▓ │   Scan Me    │   │
│  │       │ ▓▓▓▓▓▓▓ │              │   │
│  │       │ ▓▓▓▓▓▓▓ │              │   │
│  │       └─────────┘              │   │
│  └─────────────────────────────────┘   │
└─────────────────────────────────────────┘
🚀 Quick Start
Prerequisites
Python 3.8 or higher
pip package manager
Installation
bash
# 1. Clone the repository
git clone https://github.com/yourusername/linkshrink.git
cd linkshrink

# 2. Create a virtual environment (recommended)
python -m venv venv

# Activate on macOS/Linux:
source venv/bin/activate

# Activate on Windows:
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
Dependencies
Table
Package	Version	Purpose
streamlit	>=1.28.0	Web application framework
pyshorteners	>=1.0.1	URL shortening API wrapper
qrcode	>=7.4.2	QR code generation
Pillow	>=10.0.0	Image processing for QR codes
Running the App
bash
streamlit run url_shortener.py
The application will open automatically in your browser at:
plain
http://localhost:8501
📁 Project Structure
plain
linkshrink/
│
├── url_shortener.py      # Main application file
├── requirements.txt      # Python dependencies
├── README.md            # Project documentation
└── LICENSE              # MIT License
🛠️ Architecture
Component Breakdown
plain
┌─────────────────────────────────────────┐
│           UI Layer (Streamlit)          │
│  ┌─────────┐ ┌─────────┐ ┌──────────┐  │
│  │ Header  │ │  Input  │ │ Results  │  │
│  │  CSS    │ │  Field  │ │  Card    │  │
│  └─────────┘ └─────────┘ └──────────┘  │
└─────────────────────────────────────────┘
                   │
┌─────────────────────────────────────────┐
│         Service Layer (Python)          │
│  ┌──────────┐ ┌──────────┐ ┌────────┐ │
│  │  URL     │ │ Shorten  │ │  QR    │ │
│  │Validate  │ │  Engine  │ │ Generate│ │
│  └──────────┘ └──────────┘ └────────┘ │
└─────────────────────────────────────────┘
                   │
┌─────────────────────────────────────────┐
│         External APIs                   │
│  ┌─────────────────────────────────┐   │
│  │      TinyURL API (pyshorteners) │   │
│  └─────────────────────────────────┘   │
└─────────────────────────────────────────┘
Key Design Decisions
Session State Persistence: Results survive minor UI interactions via st.session_state
Client-Side Copying: Uses JavaScript navigator.clipboard to avoid server-side clipboard complexity
Error Boundaries: Comprehensive try-except blocks prevent app crashes and provide user-friendly feedback
CSS Injection: Custom styling via st.markdown(..., unsafe_allow_html=True) for a non-generic Streamlit appearance
🎨 Customization
Changing the Accent Color
Edit the CSS variables in inject_custom_css():
Python
# Electric Blue (Default)
fill_color="#00d4ff"
back_color="#1a1a1a"

# Mint Green
fill_color="#10b981"

# Neon Violet
fill_color="#8b5cf6"
Changing the Shortening Service
The app uses TinyURL by default. To switch to another provider:
Python
# In shorten_url():
# Option A: Bitly (requires API key)
return shortener.bitly.short(long_url)

# Option B: Is.gd
return shortener.isgd.short(long_url)

# Option C: Chilpit
return shortener.chilpit.short(long_url)
⚠️ Note: Some services like Bitly require an API key. See pyshorteners docs for configuration.
📋 API Reference
validate_url(url: str) -> bool
Validates URL format using urllib.parse. Ensures scheme is http/https and domain contains a dot.
shorten_url(long_url: str) -> str
Shortens a URL via TinyURL API. Raises exceptions on network failure.
generate_qr_code(url: str) -> Image.Image
Generates a QR code with high error correction and theme-matched colors.
render_copy_button(url: str) -> None
Renders a custom HTML/JS button that copies the URL to the user's clipboard.
🐛 Error Handling
Table
Scenario	User Experience
Empty Input	Red error banner: "Please enter a URL to shorten."
Invalid URL	Red error banner with format guidance
API Timeout	Friendly message: "Service temporarily unavailable. Please try again."
Network Error	Generic catch-all with exception details
🤝 Contributing
Contributions are welcome! Please follow these steps:
Fork the repository
Create a feature branch (git checkout -b feature/amazing-feature)
Commit your changes (git commit -m 'Add amazing feature')
Push to the branch (git push origin feature/amazing-feature)
Open a Pull Request
Please ensure your code:
Follows PEP 8 style guidelines
Includes docstrings for all functions
Maintains the existing dark theme aesthetic
Has been tested with streamlit run
📄 License
This project is licensed under the MIT License — see the LICENSE file for details.
🙏 Acknowledgments
Streamlit for the incredible Python web framework
pyshorteners for the URL shortening wrapper
qrcode for QR generation capabilities
TinyURL for providing a free, reliable shortening API
