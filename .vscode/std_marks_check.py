
# pass or faill on student marks oercentage base

mark1= int(input("Enter your marks for subject 1  of 75:",))
mark2= int(input("Enter your marks for subject 2 out of 75:"))
mark3= int(input("Enter your marks for subject 3 out of 75:"))
mark4= int(input("Enter your marks for subject 4 out of 75:"))

single_subjet_mark  =75
tota_subject_marks= single_subjet_mark*4

subject1_percentage= (mark1/single_subjet_mark)*100 
subject2_percentage= (mark2/single_subjet_mark)*100 
subject3_percentage= (mark3/single_subjet_mark)*100 
subject4_percentage= (mark4/single_subjet_mark)*100 

if(subject1_percentage > 33):
    print("Subject 1 is pass and percentage :",subject1_percentage)
else:
    print("Subject 1 is fail and percentaeg is :",subject1_percentage)    
if(subject2_percentage > 33):
    print("Subject 2 is pass and percentage :",subject2_percentage)
else:
    print("Subject 2 is fail and percentaeg is :",subject2_percentage)     
if(subject3_percentage > 33):
    print("Subject 3 is pass and percentage :",subject3_percentage)
else:
    print("Subject 3 is fail and percentaeg is :",subject3_percentage)     
if(subject4_percentage > 33):
    print("Subject 4 is pass and percentage :",subject4_percentage)
else:
    print("Subject 4 is fail and percentaeg is :",subject3_percentage)     


total_peercentage= (100*(mark1+mark2+mark3+mark4)/tota_subject_marks)

if(total_peercentage>40 and subject1_percentage>=33 and subject2_percentage>=33 and subject3_percentage>=33 and subject4_percentage>=33):
    print("Student is pass and total percentage is: ",total_peercentage)
else:
    print("Student is fail  total percentage is :",total_peercentage)    