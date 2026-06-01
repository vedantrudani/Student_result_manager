students = {}

while True:
    print("\n--- STUDENT RESULT MANAGER ---")
    print("1. Add Student & Marks")
    print("2. View All Students")
    print("3. Check Pass/Fail Result")
    print("4. Exit Application")
    
    choice = input("\nEnter your choice (1-4): ").strip()
    
    if choice == "1":
        name = input("Enter student name: ").strip()
        try:
            marks = int(input(f"Enter marks for {name}: "))
            students[name] = marks
            print(f"✅ {name} has been successfully saved with {marks} marks!")
        except ValueError:
            print("❌ Error: Marks must be a whole number! Please try again.")
            
    elif choice == "2":
        if not students:
            print("📭 No student records found yet. Try adding one first!")
        else:
            print("\n--- Current Student Roster ---")
            for name, marks in students.items():
                print(f"• {name}: {marks} Marks")
                
    elif choice == "3":
        search_name = input("Enter the student's name to audit: ").strip()
        if search_name in students:
            student_marks = students[search_name]
            if student_marks >= 40:
                print(f"🎉 Result for {search_name}: PASSED! (Score: {student_marks}/100)")
            else:
                print(f"⚠️ Result for {search_name}: FAILED. (Score: {student_marks}/100)")
        else:
            print(f"❌ Error: '{search_name}' is not in our system database.")
            
    elif choice == "4":
        print("👋 Exiting system. Thank you for using Student Result Manager!")
        break
        
    else:
        print("🚫 Invalid choice! Please enter a number between 1 and 4.")