import streamlit as st
import requests
from PIL import Image
from io import BytesIO
import re

def is_prompt_safe(prompt):
    banned = ["nude", "sex", "blood", "weapon", "kill", "violence", "drugs",
              "porn", "terror", "shoot", "dead", "abuse", "naked", "nsfw"]
    pattern = re.compile("|".join(banned), re.IGNORECASE)
    return not pattern.search(prompt)

def generate_image(prompt):
    if not is_prompt_safe(prompt):
        return None, "⚠ Unsafe prompt detected."
    
    try:
       
        url = f"https://image.pollinations.ai/prompt/{requests.utils.quote(prompt)}"
        
        response = requests.get(url, timeout=30)
        
        if response.status_code == 200:
            return response.content, None
        else:
            return None, f"❌ Error {response.status_code}"
            
    except Exception as e:
        return None, f"❌ Error: {str(e)}"

def main():
    st.set_page_config(page_title="AI Image Generator", page_icon="🎨")
    
    st.title("🎨 AI Image Generator")
    st.write("Create images from text - No API key needed!")
    
    prompt = st.text_area(
        "📝 Describe your image:",
        height=100,
        placeholder="A beautiful sunset over mountains..."
    )
    
    if st.button("✨ Generate Image", type="primary"):
        if not prompt.strip():
            st.warning("Please enter a description.")
            return
            
        with st.spinner("🎨 Generating..."):
            img_bytes, error = generate_image(prompt.strip())
        
        if error:
            st.error(error)
        else:
            img = Image.open(BytesIO(img_bytes))
            st.image(img, use_container_width=True)
            st.success("✅ Done!")
            
            st.download_button(
                "⬇ Download",
                data=img_bytes,
                file_name="ai_image.png",
                mime="image/png"
            )

if __name__ == "__main__":
    main()