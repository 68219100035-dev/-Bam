#สามารถเปลี่ยนชื่อไฟล์ได้ ตรงคำว่า testapp แต่ละต้องตรงกับด้านล่าง
import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="Candy C lce Cream",
    page_icon="🎟️"
)

#แสดงขาดไอศกรีม
prices = {
    "เล็ก":25,
    "กลาง":35,
    "ใหญ่":45
}

#แสดงหัวข้อเว็บไซต์
st.title("CANDY ICE CREAM")
st.write("ระบบสั่งซื้อไอศกรีมออนไลน์")

st.divider()

#แสดงขนาดไอศกรีม
st.subheader("ขนาดไอศครีม")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("ขนาดเล็ก")
  st.write("25 บาท")

with col2:
  st.info("ขนาดกลาง")
  st.write("35 บาท")

with col3:
  st.info("ขนาดใหญ่")
  st.write("45 บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มสั่งซื้อไอศกรีม")
name = st.text_input("ชื่อลูกค้า")
ticket = st.selectbox(
    "เลือกรถชาติไอศกรีม",
    ["วานิลา","ช็อกโกแลต","สตลอว์เบอร์รี่"]
)
quantity = st.number_input(
    "จำนวนไอศครีม",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคาตั๋ว
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อถ้วย: ",price,"บาท")
st.write("จำนวน: ",quantity,"ถ้วย")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งซื้อ"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้ซื้อ")
  else:
    st.success("สั่งซื้อตั๋วเรียบร้อยแล้ว!")

    st.subheader("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้ซื้อ:",name)
    st.write("รสชาติ:",ticket)
    st.write("ขนาด:",quantity,"ถ้วย")
    st.write("ราคาต่อถ้วย:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("BOOKING MUSIC FESTIVAL")
