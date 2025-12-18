import streamlit as st
import qrcode
from io import BytesIO
import uuid
from PIL import Image
from gtts import gTTS
import base64


#QR GENERATION FUNCTION

def generate_qr(data):
    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="White")
    return img

#STREAMLIT UI
 
st.title("Metro Ticket + cab Booking System with QR")

stations = ["Ameerpet","Erragadda","Bharath nagar","Moosapet"]
name = st.text_input("Passenger Name")
source=st.selectbox("Source Station", stations)
destination=st.selectbox("Destination station",stations)
no_tickets=st.number_input("Number of Tickets",min_value=1, value=1)

#Need of cab

st.subheader("Do you need a Cab?")
cab_required = st.radio("", ["NO", "YES"], horizontal=True)

pickup_location = ""
drop_location = ""
cab_charge = 0

if cab_required == "YES":
    pickup_location = st.text_input("Enter pickup Location")
    drop_location = st.text_input("Enter Drop Location")
    cab_charge = 100 if cab_required == "YES" else 0

#Price Calculation

price_per_ticket = 30
ticket_amount =  no_tickets * price_per_ticket
total_amount = ticket_amount + cab_charge

st.info(f" Ticket Amount: (total_amount)")

#BOOK BUTTON

if st.button("Book"):
    if name.strip() == "":
        st.error("Please enter passenger name")
    elif source == destination:
        st.error("From and To stations cannot be same")
    elif cab_required == "YES" and drop_location.strip() == "":
        st.error("Please enter drop location")
    else:
        booking_id = str(uuid.uuid4())[:8]

        qr_data = (
            f"Booking ID: {booking_id}\n"
            f"Name: {name}\n"
            f"From: {source}\n"
            f"To: {destination}\n"
            f"Tickets: {no_tickets}\n"
            f"Cab: {cab_required}\n"
            f"Drop: {drop_location if cab_required == 'YES' else 'N/A'}\n"
            f"Total Amount:{total_amount}"
        )

        qr_img = generate_qr(qr_data)
        buf = BytesIO()
        qr_img.save(buf, format="PNG")

        st.success("Booking Successful!")

        # ---------------- DETAILS OUTPUT ----------------
        st.subheader(" Ticket Details")
        st.write(f"*Booking ID:* {booking_id}")
        st.write(f"*Passenger:* {name}")
        st.write(f"*Route:* {source}{destination}")
        st.write(f"*Tickets:* {no_tickets}")

        if cab_required == "YES":
            st.write("*Cab Booked*")
            st.write(f"*pickup Location:* {pickup_location}")
            st.write(f"*Drop Location:* {drop_location}")
        else:
            st.write("*Metro Ticket Only*")

        st.write(f"*Total Paid:* {total_amount}")

        st.image(buf.getvalue(),width=250)


        
