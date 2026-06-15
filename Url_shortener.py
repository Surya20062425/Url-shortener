"""
URL Shortener Application
=========================

A modern, dark-themed URL shortener built with Streamlit.
Features URL validation, TinyURL integration, QR code generation,
one-click clipboard copying, and robust error handling.

Dependencies:
    pip install streamlit>=1.28.0 pyshorteners>=1.0.1 qrcode>=7.4.2 Pillow>=10.0.0

Usage:
    streamlit run url_shortener.py
"""

import streamlit as st
import pyshorteners
import qrcode
from PIL import Image
import io
import json
from urllib.parse import urlparse
from typing import Optional, Tuple


# =============================================================================
# CONFIGURATION
# =============================================================================

def configure_page() -> None:
    """Configure Streamlit page settings and initialize session state."""
    st.set_page_config(
        page_title="LinkShrink | Modern URL Shortener",
        page_icon="🔗",
        layout="centered",
        initial_sidebar_state="collapsed",
    )

    # Initialize session state variables for persistence across reruns
    if "shortened_url" not in st.session_state:
        st.session_state.shortened_url = None
    if "qr_bytes" not in st.session_state:
        st.session_state.qr_bytes = None
    if "error_message" not in st.session_state:
        st.session_state.error_message = None
    if "success_trigger" not in st.session_state:
        st.session_state.success_trigger = False


# =============================================================================
# CUSTOM CSS THEME
# =============================================================================

def inject_custom_css() -> None:
    """
    Inject custom CSS to override Streamlit's default theme.
    Creates a deep charcoal dark mode with electric blue neon accents.
    """
    custom_css = """
    <style>
        /* ─── Global Background & Typography ─── */
        .stApp {
            background: linear-gradient(135deg, #0f0f0f 0%, #1a1a1a 50%, #0d0d0d 100%);
            color: #e0e0e0;
            font-family: 'Segoe UI', 'Roboto', sans-serif;
        }
        
        /* Main container max-width for centered layout */
        .block-container {
            max-width: 700px;
            padding-top: 3rem;
            padding-bottom: 3rem;
        }
        
        /* ─── Header Styling ─── */
        .app-header {
            text-align: center;
            margin-bottom: 2.5rem;
            animation: fadeInDown 0.8s ease-out;
        }
        
        .app-icon {
            font-size: 3.5rem;
            margin-bottom: 0.5rem;
            filter: drop-shadow(0 0 15px rgba(0, 212, 255, 0.4));
        }
        
        .app-title {
            font-size: 2.5rem;
            font-weight: 800;
            color: #ffffff;
            letter-spacing: -0.5px;
            margin-bottom: 0.5rem;
            background: linear-gradient(90deg, #00d4ff, #8b5cf6);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .app-subtitle {
            font-size: 1.05rem;
            color: #a0a0a0;
            font-weight: 400;
            letter-spacing: 0.5px;
        }
        
        /* ─── Input Fields ─── */
        .stTextInput > div > div > input {
            background-color: #1e1e1e !important;
            color: #ffffff !important;
            border: 1px solid #333333 !important;
            border-radius: 12px !important;
            padding: 14px 18px !important;
            font-size: 1rem !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3) !important;
        }
        
        .stTextInput > div > div > input:focus {
            border-color: #00d4ff !important;
            box-shadow: 0 0 0 3px rgba(0, 212, 255, 0.15), 0 2px 8px rgba(0, 0, 0, 0.3) !important;
        }
        
        .stTextInput > div > div > input::placeholder {
            color: #666666 !important;
        }
        
        /* ─── Buttons ─── */
        .stButton > button {
            width: 100%;
            background: linear-gradient(135deg, #00d4ff 0%, #0099cc 100%) !important;
            color: #000000 !important;
            font-weight: 700 !important;
            font-size: 1.05rem !important;
            padding: 14px 24px !important;
            border-radius: 12px !important;
            border: none !important;
            cursor: pointer;
            transition: all 0.3s ease !important;
            box-shadow: 0 4px 15px rgba(0, 212, 255, 0.3) !important;
            letter-spacing: 0.5px;
        }
        
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 25px rgba(0, 212, 255, 0.5) !important;
            background: linear-gradient(135deg, #00e5ff 0%, #00aadd 100%) !important;
        }
        
        .stButton > button:active {
            transform: translateY(0px);
        }
        
        /* ─── Secondary Buttons (Download/Copy) ─── */
        .secondary-btn > button {
            background: transparent !important;
            color: #00d4ff !important;
            border: 1px solid #00d4ff !important;
            box-shadow: none !important;
            font-weight: 600 !important;
        }
        
        .secondary-btn > button:hover {
            background: rgba(0, 212, 255, 0.1) !important;
            box-shadow: 0 0 15px rgba(0, 212, 255, 0.2) !important;
        }
        
        /* ─── Result Container ─── */
        .result-container {
            background: linear-gradient(145deg, #1a1a1a, #222222);
            border: 1px solid #333333;
            border-radius: 16px;
            padding: 1.5rem;
            margin-top: 2rem;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
            animation: fadeInUp 0.6s ease-out;
        }
        
        .result-label {
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            color: #888888;
            margin-bottom: 0.5rem;
            font-weight: 600;
        }
        
        .url-display {
            background: #0f0f0f;
            border: 1px solid #2a2a2a;
            border-radius: 10px;
            padding: 12px 16px;
            font-family: 'Courier New', monospace;
            font-size: 1rem;
            color: #00d4ff;
            word-break: break-all;
            margin-bottom: 1rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
        }
        
        /* ─── Copy Button (HTML/JS) ─── */
        .copy-btn {
            background: #00d4ff;
            color: #000;
            border: none;
            border-radius: 8px;
            padding: 8px 16px;
            font-weight: 700;
            font-size: 0.85rem;
            cursor: pointer;
            transition: all 0.2s ease;
            white-space: nowrap;
            flex-shrink: 0;
        }
        
        .copy-btn:hover {
            background: #00e5ff;
            box-shadow: 0 0 12px rgba(0, 212, 255, 0.4);
        }
        
        .copy-btn.copied {
            background: #10b981;
            color: #fff;
        }
        
        /* ─── QR Code Container ─── */
        .qr-container {
            text-align: center;
            padding: 1rem;
        }
        
        .qr-label {
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            color: #888888;
            margin-bottom: 1rem;
            font-weight: 600;
        }
        
        /* ─── Alerts & Feedback ─── */
        .stSuccess {
            background: rgba(16, 185, 129, 0.1) !important;
            border: 1px solid rgba(16, 185, 129, 0.3) !important;
            color: #10b981 !important;
            border-radius: 12px !important;
        }
        
        .stError {
            background: rgba(239, 68, 68, 0.1) !important;
            border: 1px solid rgba(239, 68, 68, 0.3) !important;
            color: #ef4444 !important;
            border-radius: 12px !important;
        }
        
        /* ─── Spinner ─── */
        .stSpinner > div {
            border-top-color: #00d4ff !important;
        }
        
        /* ─── Divider ─── */
        hr {
            border-color: #2a2a2a !important;
            margin: 2rem 0 !important;
        }
        
        /* ─── Animations ─── */
        @keyframes fadeInDown {
            from { opacity: 0; transform: translateY(-20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        /* ─── Footer ─── */
        .footer {
            text-align: center;
            margin-top: 3rem;
            padding-top: 2rem;
            border-top: 1px solid #2a2a2a;
            color: #555555;
            font-size: 0.85rem;
        }
    </style>
    """
    st.markdown(custom_css, unsafe_allow_html=True)


# =============================================================================
# CORE FUNCTIONALITY
# =============================================================================

def validate_url(url: str) -> bool:
    """
    Validate that the provided string is a properly formatted HTTP/HTTPS URL.
    
    Args:
        url: The URL string to validate.
        
    Returns:
        bool: True if valid, False otherwise.
    """
    try:
        parsed = urlparse(url.strip())
        # Ensure scheme is http/https and netloc (domain) is present
        return all([
            parsed.scheme in ["http", "https"],
            parsed.netloc,
            "." in parsed.netloc  # Ensure there's at least a dot in domain
        ])
    except Exception:
        return False


def shorten_url(long_url: str) -> str:
    """
    Shorten a URL using the TinyURL API via pyshorteners.
    
    Args:
        long_url: The original long URL to shorten.
        
    Returns:
        str: The shortened TinyURL.
        
    Raises:
        Exception: If the shortening service fails.
    """
    shortener = pyshorteners.Shortener()
    # TinyURL is reliable, free, and requires no API key
    return shortener.tinyurl.short(long_url)


def generate_qr_code(url: str) -> Image.Image:
    """
    Generate a styled QR code image for the given URL.
    
    Args:
        url: The URL to encode in the QR code.
        
    Returns:
        PIL.Image.Image: The generated QR code image.
    """
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=12,
        border=2,
    )
    qr.add_data(url)
    qr.make(fit=True)
    
    # Generate with theme-matching colors: neon blue on dark charcoal
    img = qr.make_image(
        fill_color="#00d4ff",
        back_color="#1a1a1a"
    )
    
    # Convert to RGBA for better compatibility
    if img.mode != "RGBA":
        img = img.convert("RGBA")
    
    return img


def convert_image_to_bytes(img: Image.Image, format: str = "PNG") -> bytes:
    """
    Convert a PIL Image to bytes for download/display.
    
    Args:
        img: The PIL Image to convert.
        format: The image format (default PNG).
        
    Returns:
        bytes: The image data as bytes.
    """
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format=format)
    return img_byte_arr.getvalue()


# =============================================================================
# UI COMPONENTS
# =============================================================================

def render_header() -> None:
    """Render the application header with icon, title, and subtitle."""
    header_html = """
    <div class="app-header">
        <div class="app-icon">🔗</div>
        <h1 class="app-title">LinkShrink</h1>
        <p class="app-subtitle">Transform long, messy URLs into clean, shareable links instantly</p>
    </div>
    """
    st.markdown(header_html, unsafe_allow_html=True)


def render_url_input() -> str:
    """
    Render the URL input field with validation styling.
    
    Returns:
        str: The user-entered URL.
    """
    return st.text_input(
        label="Enter your URL",
        placeholder="https://example.com/your-very-long-url-here...",
        label_visibility="collapsed",
        key="url_input",
    )


def render_copy_button(url: str) -> None:
    """
    Render a custom HTML/JS copy-to-clipboard button.
    Uses the navigator.clipboard API for one-click copying.
    
    Args:
        url: The URL to copy to clipboard.
    """
    # Properly escape the URL for JavaScript injection
    safe_url = json.dumps(url)
    
    copy_html = f"""
    <div class="url-display">
        <span style="flex: 1; overflow: hidden; text-overflow: ellipsis;">{url}</span>
        <button class="copy-btn" onclick="
            navigator.clipboard.writeText({safe_url});
            this.innerText = '✓ Copied';
            this.classList.add('copied');
            setTimeout(() => {{
                this.innerText = 'Copy';
                this.classList.remove('copied');
            }}, 2000);
        ">
            Copy
        </button>
    </div>
    """
    st.markdown(copy_html, unsafe_allow_html=True)


def render_result_section(short_url: str, qr_bytes: bytes) -> None:
    """
    Render the results section with the shortened URL and QR code.
    
    Args:
        short_url: The generated short URL.
        qr_bytes: The QR code image as bytes.
    """
    st.markdown('<div class="result-container">', unsafe_allow_html=True)
    
    # Two-column layout: URL on left, QR on right
    col1, col2 = st.columns([1.2, 0.8])
    
    with col1:
        st.markdown('<div class="result-label">Shortened URL</div>', unsafe_allow_html=True)
        render_copy_button(short_url)
        
        # Download QR button below the URL
        st.download_button(
            label="📥 Download QR Code",
            data=qr_bytes,
            file_name="qr_code.png",
            mime="image/png",
            use_container_width=True,
            key="download_qr",
        )
    
    with col2:
        st.markdown('<div class="qr-label">Scan Me</div>', unsafe_allow_html=True)
        st.image(
            qr_bytes,
            use_container_width=True,
            output_format="PNG",
        )
    
    st.markdown('</div>', unsafe_allow_html=True)


def render_footer() -> None:
    """Render the application footer."""
    footer_html = """
    <div class="footer">
        <p>Built with Streamlit • Fast, Free & Secure</p>
    </div>
    """
    st.markdown(footer_html, unsafe_allow_html=True)


# =============================================================================
# MAIN APPLICATION LOGIC
# =============================================================================

def main() -> None:
    """Main application entry point."""
    # ─── Setup ───
    configure_page()
    inject_custom_css()
    
    # ─── Header ───
    render_header()
    
    # ─── Input Section ───
    long_url = render_url_input()
    
    # Center the button using columns
    _, btn_col, _ = st.columns([1, 2, 1])
    with btn_col:
        shorten_clicked = st.button("⚡ Shorten URL", use_container_width=True)
    
    st.markdown("<hr>", unsafe_allow_html=True)
    
    # ─── Processing ───
    if shorten_clicked:
        # Reset states
        st.session_state.error_message = None
        st.session_state.shortened_url = None
        st.session_state.qr_bytes = None
        
        # Validate input
        if not long_url or not long_url.strip():
            st.session_state.error_message = "Please enter a URL to shorten."
        elif not validate_url(long_url):
            st.session_state.error_message = (
                "Invalid URL format. Please ensure it starts with "
                "**http://** or **https://** and contains a valid domain."
            )
        else:
            # Attempt shortening with loading state
            try:
                with st.spinner("✨ Generating your short link... Please wait"):
                    # Shorten the URL
                    short_url = shorten_url(long_url.strip())
                    
                    # Generate QR code
                    qr_img = generate_qr_code(short_url)
                    qr_bytes = convert_image_to_bytes(qr_img)
                    
                    # Persist to session state
                    st.session_state.shortened_url = short_url
                    st.session_state.qr_bytes = qr_bytes
                    st.session_state.success_trigger = True
                    
            except pyshorteners.exceptions.ShorteningErrorException:
                st.session_state.error_message = (
                    "The URL shortening service is temporarily unavailable. "
                    "Please try again in a moment."
                )
            except Exception as e:
                st.session_state.error_message = (
                    f"An unexpected error occurred: {str(e)}"
                )
    
    # ─── Display Feedback ───
    if st.session_state.error_message:
        st.error(st.session_state.error_message)
    
    if st.session_state.success_trigger and st.session_state.shortened_url:
        # Show success toast (Streamlit 1.28+)
        try:
            st.toast("🎉 Link shortened successfully!", icon="✅")
        except Exception:
            pass  # Fallback for older Streamlit versions
        st.success("Your link is ready! Copy it below or scan the QR code.")
        st.session_state.success_trigger = False
    
    # ─── Display Results ───
    if st.session_state.shortened_url and st.session_state.qr_bytes:
        render_result_section(
            st.session_state.shortened_url,
            st.session_state.qr_bytes,
        )
    
    # ─── Footer ───
    render_footer()


# =============================================================================
# ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    main()
