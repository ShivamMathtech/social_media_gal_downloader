import streamlit as st
from downloader.async_download import process_urls_parallel
from downloader.utils import get_mime_type, sanitize_filename
from config import TEMP_DIR

st.set_page_config(page_title="Production Gallery Downloader", layout="wide")
st.title("Downloader")

urls_input = st.text_area("Enter public media URLs (one per line)")
use_yt_dlp = st.checkbox("Use yt-dlp fallback", value=True)

if st.button("Preview & Download"):
    urls = [u.strip() for u in urls_input.splitlines() if u.strip()]
    if not urls:
        st.error("Enter at least one URL")
    else:
        st.info(f"Processing {len(urls)} URLs...")
        results = process_urls_parallel(urls, TEMP_DIR, use_yt_dlp)

        for res in results:
            if res["success"]:
                title = res.get("metadata", {}).get("title") or res["path"]
                st.markdown(f"✅ {title}")
                if res["path"] and os.path.exists(res["path"]):
                    with open(res["path"], "rb") as fh:
                        st.download_button("Download", fh.read(), file_name=sanitize_filename(title), mime=get_mime_type(res["path"]))
            else:
                st.markdown(f"❌ {res['url']} — Error: {res.get('error')}")
