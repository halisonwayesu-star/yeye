def student_info(year,month,course):

     year_last= year[-2:]

     months ={'January":"01", "February":"02", "March":"03",         "April":"04","May":"05",June:"06","July":"07","August":08","September":"09","October:10","November":"11","December":"12""}

       if month in months:

            month_number=months[month]

       else :

        month_number= "00"

     words=course.split()

     abbrev=""

      for w in words :

           abbrev+=w[0].upper()

    student_id =year_last +month_number+ abbrev

    print (f  "student details": {student_id})



student_info("2025", ""January","ComputerScience")

