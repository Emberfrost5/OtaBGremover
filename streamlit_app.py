import streamlit as st
from rembg import remove
from PIL import Image
import io

# 1. ตั้งค่าหน้าตาของเว็บไซต์
st.set_page_config(page_title="Green Screen Remover", page_icon="✂️", layout="centered")

# 2. ส่วนหัวข้อบนหน้าเว็บ
st.title("✂️ Green Screen Background Remover")
st.write("อัปโหลดรูปภาพที่มีฉากหลังเป็นสีเขียว (Green Screen) เพื่อเจาะพื้นหลังออกทันที")

# 3. สร้างช่องสำหรับให้ User กดอัปโหลดรูปภาพ
uploaded_file = st.file_uploader("เลือกรูปภาพของคุณ...", type=["jpg", "jpeg", "png", "webp"])

# 4. ถ้า User มีการอัปโหลดรูปเข้ามา ให้ทำงานต่อด้านล่างนี้
if uploaded_file is not None:
    # เปิดรูปภาพที่อัปโหลดเข้ามา
    input_image = Image.open(uploaded_file)
    
    # แบ่งหน้าจอเป็น 2 ฝั่งซ้าย-ขวา
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🖼️ รูปฉากเขียวต้นฉบับ")
        st.image(input_image, use_container_width=True)
        
    with col2:
        st.subheader("✨ ผลลัพธ์โปร่งใส")
        # แสดงข้อความหมุนๆ ระหว่างที่ AI กำลังตัดรูป
        with st.spinner('กำลังเจาะฉากเขียวออก...'):
            
            # สั่งให้ AI เจาะพื้นหลังออก (จะได้เป็นภาพโปร่งใส)
            output_image = remove(input_image)
            st.image(output_image, use_container_width=True)
            
            # เตรียมไฟล์สำหรับการดาวน์โหลด (แปลงไฟล์ภาพให้เป็นระบบข้อมูลคอมพิวเตอร์)
            buf = io.BytesIO()
            output_image.save(buf, format="PNG")
            byte_im = buf.getvalue()
            
            # สร้างปุ่มสำหรับให้ User กดดาวน์โหลดไฟล์กลับไป
            st.download_button(
                label="📥 ดาวน์โหลด Transparent PNG",
                data=byte_im,
                file_name="no_green_screen.png",
                mime="image/png"
            )