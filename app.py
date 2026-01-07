import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="AI SEO Blog Generator", layout="centered")

st.title("🧠 AI SEO Blog Post Generator")
st.write("Generate SEO-optimized blogs using **Groq LLM** 🚀")

# User Inputs
product_name = st.text_input("🔹 Enter Product Name", placeholder="Wireless Noise Cancelling Headphones")
target_audience = st.text_input("🎯 Target Audience", placeholder="Students, professionals, gamers")

generate = st.button("Generate SEO Blog")

def generate_keywords(product):
    return [
        product,
        f"best {product}",
        f"{product} price in India",
        f"{product} review"
    ]

def generate_blog(product, audience, keywords):
    prompt = f"""
You are an expert SEO content writer.

Write a 150–200 word SEO-optimized blog post on the product: {product}

Target audience: {audience}

SEO Keywords to include naturally:
{', '.join(keywords)}

Tone: Professional, engaging, and informative.
Structure:
- Short introduction
- Benefits and features
- Buying recommendation
- Conclusion
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=350
    )

    return response.choices[0].message.content

if generate:
    if not product_name:
        st.warning("Please enter a product name.")
    else:
        with st.spinner("Generating SEO Blog using Groq LLM..."):
            keywords = generate_keywords(product_name)
            blog = generate_blog(product_name, target_audience, keywords)

        st.success("Blog Generated Successfully ✅")

        st.subheader("🔍 SEO Keywords")
        st.write(", ".join(keywords))

        st.subheader("📝 Generated Blog")
        st.write(blog)

        st.download_button(
            label="⬇️ Download Blog",
            data=blog,
            file_name="seo_blog.txt",
            mime="text/plain"
        )
