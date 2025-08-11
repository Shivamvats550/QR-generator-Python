import qrcode

#taking upi id in input
upi_id =input("Enter your UPI ID = ")

#upi://pay?pa=UPI_ID&pn=NAME&am=Amount&cu=CURRENCY&tn=MASSAGE(after payment)

# Defining the payment URLs based on the UPI ID and the payment app


phonepe_url =f'upi://pay?pa={upi_id}&pn= Recipion%20&mc=1234'
google_pay_url =f'upi://pay?pa={upi_id}&pn= Recipion%20&mc=1234'     #mc->means merchant code 
paytmpe_url =f'upi://pay?pa={upi_id}&pn= Recipion%20&mc=1234'


#create qr code for each payment app
phonepe_qr = qrcode.make(phonepe_url)
google_pay_qr = qrcode.make(google_pay_url)
paytmpe_qr = qrcode.make(paytmpe_url)

           
phonepe_qr.save('phonepe_qr.png')
google_pay_qr.save('google_pay_qr.png')
paytmpe_qr.save('paytmpe_qr.png')

# Display the QR codes
phonepe_qr.show()
google_pay_qr.show()
paytmpe_qr.show()

