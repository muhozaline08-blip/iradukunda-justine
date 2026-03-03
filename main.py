from academic_management import AcademicManagementSystem

# Create object and pass directory path
system = AcademicManagementSystem("student_data")

# Store student records
system.store_student_info("2024001", "iradukunda", "Level 5 NITB")
system.store_student_info("2024002", "justine", "Level 5 NITB")

# Read and display stored records
system.read_student_info()