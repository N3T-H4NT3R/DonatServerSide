import html
from .models import Patient
from django.conf import settings
from django.core.mail import EmailMessage


# def first_message():
#     html_content = '''
#     <html>
#     <head>
#         <meta charset="UTF-8">
#         <meta name="viewport" content="width=device-width, initial-scale=1.0">
#         <title>Thank You for Your Feedback!</title>
#         <style>
#             body {
#                 font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
#                 background-color: #f2f5f9;
#                 margin: 0;
#                 padding: 0;
#             }
#             .email-wrapper {
#                 width: 100%;
#                 padding: 40px 0;
#                 background-color: #f2f5f9;
#             }
#             .container {
#                 background-color: #ffffff;
#                 max-width: 600px;
#                 margin: 0 auto;
#                 border-radius: 10px;
#                 overflow: hidden;
#                 box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
#             }
#             .header {
#                 background: linear-gradient(135deg, #007bff, #00c6ff);
#                 color: white;
#                 padding: 25px;
#                 text-align: center;
#             }
#             .header h1 {
#                 margin: 0;
#                 font-size: 26px;
#             }
#             .content {
#                 padding: 30px 25px;
#                 text-align: center;
#                 color: #333;
#             }
#             .content h2 {
#                 color: #007bff;
#                 margin-bottom: 15px;
#             }
#             .content p {
#                 font-size: 16px;
#                 color: #555;
#                 line-height: 1.6;
#             }
#             .btn {
#                 display: inline-block;
#                 background-color: #007bff;
#                 color: #fff !important;
#                 padding: 12px 25px;
#                 border-radius: 5px;
#                 text-decoration: none;
#                 font-weight: bold;
#                 transition: background-color 0.3s ease;
#                 margin-top: 20px;
#             }
#             .btn:hover {
#                 background-color: #0056b3;
#             }
#             .footer {
#                 background-color: #f7f7f7;
#                 color: #888;
#                 text-align: center;
#                 padding: 15px;
#                 font-size: 13px;
#             }
#         </style>
#     </head>

#     <body>
#         <div class="email-wrapper">
#             <div class="container">
#                 <div class="header">
#                     <h1>ፈለቀች ካሳ</h1>
#                 </div>
#                 <div class="content">
#                     <h2>የተላከው ገንዘብ እውነታኛነቱ እስኪረጋገጥ ድረስ አባኮ በትግስት ይጠብኩ፡፡</h2>
#                     <center>ስለታገሱን አጅግ አድርገን አናመሰግናለን፡፡</center>
#                 </div>
#                 <div class="footer">
#                     ፈለቀች ካሳ
#                 </div>
#             </div>
#         </div>
#     </body>
#     </html>
#     '''
#     return html_content


# def Send_First_Message(email):
#     html_content = first_message()

#     send_mail = EmailMessage(
#         subject="🚑 የእርዳታ ጥሪ",
#         body=html_content,
#         from_email=settings.EMAIL_HOST_USER,
#         to=[email]
#     )
#     send_mail.from_email = "Felekech Kassa"
#     send_mail.content_subtype = "html"
#     send_mail.send(fail_silently=True)
    

def second_message(required_amount, total_amount):
    required_amount = html.escape(f"{required_amount:,}")
    total_amount = html.escape(f"{total_amount:,}")

    html_content = f'''
    <html>
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Thank You for Your Support!</title>
        <style>
            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background-color: #f2f5f9;
                margin: 0;
                padding: 0;
            }}
            .email-wrapper {{
                width: 100%;
                padding: 40px 0;
                background-color: #f2f5f9;
            }}
            .container {{
                background-color: #ffffff;
                max-width: 600px;
                margin: 0 auto;
                border-radius: 10px;
                overflow: hidden;
                box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
            }}
            .header {{
                background: linear-gradient(135deg, #007bff, #00c6ff);
                color: white;
                padding: 10px;
                text-align: center;
            }}
            .content {{
                padding: 30px 25px;
                text-align: center;
                color: #333;
            }}
            .btn {{
                display: inline-block;
                background-color: #007bff;
                color: #fff !important;
                padding: 12px 25px;
                border-radius: 5px;
                text-decoration: none;
                font-weight: bold;
                transition: background-color 0.3s ease;
                margin-top: 20px;
            }}
            .btn:hover {{
                background-color: #0056b3;
            }}
            .footer {{
                background-color: #f7f7f7;
                color: #888;
                text-align: center;
                padding: 15px;
                font-size: 13px;
            }}
        </style>
    </head>
    <body>
        <div class="email-wrapper">
            <div class="container">
                <div class="header">
                    <h1>🚑 የእርዳታ ጥሪ</h1>
                </div>
                <div class="content">
                    <h2>ላገረክልኝ የገንዘብ እርዳታ እጅግ በጣም አመሰግናለሁ፡፡</h2>
                    <center><h1>አግዚአብሔር ይስጥልኝ፡፡</h1></center>
                    <p>አጠቃላይ ለህክምና የሚያስፈልገው የገንዘብ 
                    መጠን {required_amount} ብር ሲሆን አስካሁን ድረስ {total_amount} ብር መሰብሰብ ችለናል፡፡</p>
                    <a href="" class="btn">ዝርዝሩን ለማየት</a>
                </div>
                <div class="footer">
                    አሁንም በድጋሚ አግዚአብሔር ይስጥልኝ፡፡
                </div>
            </div>
        </div>
    </body>
    </html>
    '''
    return html_content


def Send_Second_Message(email):
    required_amount = Patient.objects.first().needed_amount
    total_amount = Patient.objects.first().current_amount
    html_content = second_message(required_amount, total_amount)

    send_mail = EmailMessage(
        subject="🚑 የእርዳታ ጥሪ",
        body=html_content,
        from_email={settings.EMAIL_HOST_USER},
        to=[email],
    )
    send_mail.content_subtype = "html"
    send_mail.send(fail_silently=False)

