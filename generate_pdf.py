import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch

def create_dummy_handbook(filename="handbook.pdf"):
    c = canvas.Canvas(filename, pagesize=letter)
    
    # Page 1
    c.setFont("Helvetica-Bold", 24)
    c.drawString(2 * inch, 10 * inch, "Student Handbook 2026")
    
    c.setFont("Helvetica", 12)
    c.drawString(1 * inch, 9 * inch, "Welcome to the University!")
    c.drawString(1 * inch, 8.5 * inch, "1. Attendance Policy:")
    c.drawString(1 * inch, 8 * inch, "Students must attend at least 80% of all scheduled classes.")
    c.drawString(1 * inch, 7.5 * inch, "Failure to meet the attendance requirement may result in failing the course.")
    
    c.drawString(1 * inch, 6.5 * inch, "2. Grading System:")
    c.drawString(1 * inch, 6 * inch, "A: 90-100%, B: 80-89%, C: 70-79%, D: 60-69%, F: Below 60%.")
    
    c.drawString(1 * inch, 5 * inch, "3. Academic Integrity:")
    c.drawString(1 * inch, 4.5 * inch, "Plagiarism is strictly prohibited and will result in expulsion.")
    
    c.showPage()
    
    # Page 2
    c.setFont("Helvetica-Bold", 16)
    c.drawString(1 * inch, 10 * inch, "Campus Facilities")
    
    c.setFont("Helvetica", 12)
    c.drawString(1 * inch, 9 * inch, "1. Library Hours:")
    c.drawString(1 * inch, 8.5 * inch, "The main library is open from 8:00 AM to 10:00 PM on weekdays.")
    c.drawString(1 * inch, 8 * inch, "On weekends, it is open from 10:00 AM to 6:00 PM.")
    
    c.drawString(1 * inch, 7 * inch, "2. Gym Membership:")
    c.drawString(1 * inch, 6.5 * inch, "The campus gym is free for all enrolled students. Bring your student ID.")
    
    c.drawString(1 * inch, 5.5 * inch, "3. Health Center:")
    c.drawString(1 * inch, 5 * inch, "Located in Building B, open 24/7 for emergencies.")
    
    c.showPage()
    c.save()

if __name__ == "__main__":
    if not os.path.exists("handbook.pdf"):
        create_dummy_handbook("handbook.pdf")
        print("Created dummy handbook.pdf")
    else:
        print("handbook.pdf already exists.")
