from fastapi import FastAPI,HTTPException
app = FastAPI()

def read_csv_file(file_path):
    """
    Reads a CSV file and returns its contents as a list of dictionaries.
    
    Args:
        file_path (str): The path to the CSV file."""
    import csv
    with open(file_path, mode='r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        data = [row for row in reader]  
        
    return data

def validate_studentName(student_name):
    """
    Validates the student name to ensure it is a non-empty string.
    
    Args:
        student_name (str): The name of the student to validate.
        
    Returns:
        bool: True if the student name is valid, False otherwise.
    """
    if isinstance(student_name, str) and student_name.strip():
        return True
    return False

#validat email id format and unique email id in the csv file
def validate_emailId_and_unique(email_id, file_path):
    """
    Validates the email ID format and checks for uniqueness in the CSV file.
    
    Args:
        email_id (str): The email ID to validate.
        file_path (str): The path to the CSV file containing student records."""
    
    import re
    import csv
    
    # Validate email format using regex
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(email_pattern, email_id):
        return False, "Invalid email format."
    
    # Check for uniqueness in the CSV file
    with open(file_path, mode='r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            if row["email"] == email_id:
                return False, "Email ID already exists."
    
    return True, "Email ID is valid and unique."

#Validate course name is one of the three courses with case insensitive comparison
def validate_course(course_name):
    """
    Validates the course name to ensure it is one of the predefined courses.
    
    Args:
        course_name (str): The name of the course to validate."""
    valid_courses = ["Python", "Playwright", "FastAPI"]
    valid_lower = [course.lower() for course in valid_courses]
    
    if isinstance(course_name, str) and course_name.strip().lower() in valid_lower:
        return True
    return False


#fee_paid must be a non-negative integer and must not exceed the selected course's total fee.
def validate_fee_paid(fee_paid, course_name):
    """
    Validates the fee paid to ensure it is a non-negative integer and does not exceed the total fee for the selected course.
    
    Args:
        fee_paid (int): The amount of fee paid by the student.
        course_name (str): The name of the course selected by the student."""
    course_fees = {
        "python": 12000,
        "playwright": 15000,
        "fastapi": 10000
    }
    
    if not isinstance(fee_paid, int) or fee_paid < 0:
        return False, "Fee paid must be a non-negative integer."
    
    total_fee = course_fees.get(course_name.lower())
    if total_fee is None:
        return False, "Invalid course name."
    
    if fee_paid > total_fee:
        return False, f"Fee paid cannot exceed the total fee of {total_fee} for the selected course."
    
    return True, "Fee paid is valid."

#Allowed status values: Active, Completed, Cancelled
#An enrollment can be marked Completed only when fee_paid equals the full course fee.

def validate_status(status, fee_paid, course_name):
    """
    Validates the enrollment status to ensure it is one of the allowed values and checks if it can be marked as Completed based on the fee paid.
    
    Args:
        status (str): The enrollment status to validate.
        fee_paid (int): The amount of fee paid by the student.
        course_name (str): The name of the course selected by the student."""
    allowed_statuses = ["Active", "Completed", "Cancelled"]
    
    if status.lower() not in [s.lower() for s in allowed_statuses]:
        return False, f"Status must be one of {allowed_statuses}."
    
    if status == "Completed":
        course_fees = {
            "python": 12000,
            "playwright": 15000,
            "fastapi": 10000
        }
        total_fee = course_fees.get(course_name.lower())
        if total_fee is None:
            return False, "Invalid course name."
        
        if int(fee_paid) < total_fee:
            return False, f"Enrollment can only be marked as Completed when fee_paid equals the full course fee of {total_fee}."
        elif int(fee_paid) > total_fee:
            return False, f"Fee paid cannot exceed the total fee of {total_fee} for the selected course."
    return True, "Status is valid."

#A Cancelled enrollment cannot be changed back to Active or Completed. case insensitive comparison
def validate_status_change(current_status, new_status):
    """
    Validates the change of enrollment status to ensure that a Cancelled enrollment cannot be changed back to Active or Completed.
    
    Args:
        current_status (str): The current enrollment status.
        new_status (str): The new enrollment status to validate."""
    if current_status.lower() == "cancelled" and new_status.lower() in ["active", "completed"]:
        return False, "A Cancelled enrollment cannot be changed back to Active or Completed."
    
    return True, "Status change is valid."



'''GET /enrollments
   Return all enrollments.
   Optional query parameters:
   - course: filter by course name
   - status: filter by enrollment status
   - search: partial match on student_name, case-insensitive
   Multiple filters must work together (AND logic).'''

@app.get("/enrollments")
def get_enrollments(course: str = None, status: str = None, search: str = None):

    enrollments = []
    enrollments = read_csv_file("enrollments.csv")
    
    
    # Apply filters
    if course:
        enrollments = [e for e in enrollments if e["course"].lower() == course.lower()]
    if status:
        enrollments = [e for e in enrollments if e["status"].lower() == status.lower()]
    if search:
        enrollments = [e for e in enrollments if search.lower() in e["student_name"].lower()]
    
    return {"enrollments": enrollments}




"""GET /enrollments/{enrollment_id}
   Return one enrollment by ID.
   Return 404 if not found."""
@app.get("/enrollments/{enrollment_id}")
def get_enrollment_by_id(enrollment_id: str):
    enrollments = read_csv_file("enrollments.csv")
    for enrollment in enrollments:
        if enrollment["enrollment_id"] == enrollment_id:
            return {"enrollment": enrollment}
    raise HTTPException(status_code=404, detail="Enrollment not found.")



'''POST /enrollments
   Create a new enrollment and save it to enrollments.csv.
   Generate a unique enrollment_id on the server.
   Input example:
   {"student_name":"Divya","email":"divya@example.com","course":"FastAPI","fee_paid":5000}
   Return 201 Created with the complete new record.
   Return 409 Conflict for a duplicate email.
   New enrollments always start with status = Active.
   '''
@app.post("/enrollments", status_code=201)
def create_enrollment(enrollment: dict):

    if not all(key in enrollment for key in ["student_name", "email", "course", "fee_paid"]):
        raise HTTPException(status_code=400, detail="Missing required fields. Required fields: student_name, email, course, fee_paid.")
    # Validate student_name
    if not validate_studentName(enrollment.get("student_name")):
        raise HTTPException(status_code=400, detail="Invalid student name.")
    
    # Validate email_id and uniqueness
    is_valid_email, email_message = validate_emailId_and_unique(enrollment.get("email"), "enrollments.csv")
    if not is_valid_email:
        raise HTTPException(status_code=409, detail=email_message)
    
    # Validate course
    if not validate_course(enrollment.get("course")):
        raise HTTPException(status_code=400, detail="Invalid course name. Must be one of: Python, Playwright, FastAPI.")

    # Validate fee_paid
    is_valid_fee, fee_message = validate_fee_paid(enrollment.get("fee_paid"), enrollment.get("course"))
    if not is_valid_fee:
        raise HTTPException(status_code=400, detail=fee_message)
    
    # Generate unique enrollment_id incremented from the last enrollment_id in the CSV file. If no records exist, start with "1".
    enrollments = read_csv_file("enrollments.csv")
    if enrollments:
        last_id = max(int(e["enrollment_id"]) for e in enrollments)
        enrollment_id = f"{last_id + 1}"
    else:
        enrollment_id = 1

    def default_course():
        if enrollment.get("course").lower() == "fastapi":
            return "FastAPI"
        elif enrollment.get("course").lower() == "playwright":
            return "Playwright"
        else:
            return "Python"

    # Create new enrollment record
    new_enrollment = {
        "enrollment_id": enrollment_id,
        "student_name": enrollment.get("student_name"),
        "email": enrollment.get("email"),
        "course": default_course(),
        "fee_paid": enrollment.get("fee_paid"),
        "status": "Active"
    }
    
    # Read existing enrollments and append the new one
    enrollments = read_csv_file("enrollments.csv")
    enrollments.append(new_enrollment)
    
    # Write back to CSV
    fieldnames = new_enrollment.keys()
    with open("enrollments.csv", mode='w', newline='', encoding='utf-8') as csvfile:
        import csv
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(enrollments)
    
    return {"enrollment": new_enrollment}



'''DELETE /enrollments/{enrollment_id}
   Permanently delete the row from enrollments.csv.
   Return 204 No Content, or 404 if not found.'''
@app.delete("/enrollments/{enrollment_id}", status_code=204)
def delete_enrollment_by_id(enrollment_id: str):
    enrollments = read_csv_file("enrollments.csv")
    # Filter out the enrollment with the specified ID
    updated_enrollments = [e for e in enrollments if e["enrollment_id"] != enrollment_id]
    
    if len(updated_enrollments) == len(enrollments):
        raise HTTPException(status_code=404, detail="Enrollment not found.")
    
    # Write the updated data back to the CSV file
    fieldnames = updated_enrollments[0].keys() if updated_enrollments else enrollments[0].keys()
    with open("enrollments.csv", mode='w', newline='', encoding='utf-8') as csvfile:
        import csv
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(updated_enrollments)
    
    return {"message": "Enrollment deleted successfully."}




    '''PUT /enrollments/{enrollment_id}
   Replace all editable fields of an existing enrollment.
   Require student_name, email, course, fee_paid, and status in the body.
   Preserve enrollment_id. Apply all validation and business rules.
   Example:
   {"student_name":"Divya R","email":"divya@example.com","course":"FastAPI","fee_paid":10000,"status":"Completed"}
   Return 200 OK; 404 if the ID does not exist.'''
@app.put("/enrollments/{enrollment_id}")
def update_enrollment(enrollment_id: str, updated_data: dict):
    #Require student_name, email, course, fee_paid, and status in the body.
    if not all(key in updated_data for key in ["student_name", "email", "course", "fee_paid", "status"]):
        raise HTTPException(status_code=400, detail="Missing required fields. Required fields: student_name, email, course, fee_paid, status.")

    enrollments = read_csv_file("enrollments.csv")
    enrollment_to_update = next((e for e in enrollments if e["enrollment_id"] == enrollment_id), None)
    
    if not enrollment_to_update:
        raise HTTPException(status_code=404, detail="Enrollment not found.")
    
    # Validate student_name
    if not validate_studentName(updated_data.get("student_name")):
        raise HTTPException(status_code=400, detail="Invalid student name.")
    
    # Validate email_id and uniqueness (excluding the current enrollment)
    is_valid_email, email_message = validate_emailId_and_unique(updated_data.get("email"), "enrollments.csv")
    if not is_valid_email and updated_data.get("email") != enrollment_to_update["email"]:
        raise HTTPException(status_code=400, detail=email_message)
    
    # Validate course
    if not validate_course(updated_data.get("course")):
        raise HTTPException(status_code=400, detail="Invalid course name. Must be one of: Python, Playwright, FastAPI.")

    # Validate fee_paid
    is_valid_fee, fee_message = validate_fee_paid(updated_data.get("fee_paid"), updated_data.get("course"))
    if not is_valid_fee:
        raise HTTPException(status_code=400, detail=fee_message)

    # Validate status
    is_valid_status, status_message = validate_status(updated_data.get("status"), updated_data.get("fee_paid"), updated_data.get("course"))
    if not is_valid_status:
        raise HTTPException(status_code=400, detail=status_message)

    # Validate status change
    is_valid_status_change, status_change_message = validate_status_change(enrollment_to_update.get("status"), updated_data.get("status"))
    if not is_valid_status_change:
        raise HTTPException(status_code=400, detail=status_change_message)
    
    
    # Update the enrollment record
    enrollment_to_update.update({
        "student_name": updated_data.get("student_name"),
        "email": updated_data.get("email"),
        "course": updated_data.get("course"),
        "fee_paid": updated_data.get("fee_paid"),
        "status": updated_data.get("status")
    })
    
    # Write back to CSV
    fieldnames = enrollment_to_update.keys()
    with open("enrollments.csv", mode='w', newline='', encoding='utf-8') as csvfile:
        import csv
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(enrollments)
    
    return {"enrollment": enrollment_to_update}



'''PATCH /enrollments/{enrollment_id}
   Update only the fields provided. Unspecified fields must remain unchanged.
   Example: {"fee_paid":10000,"status":"Completed"}
   A patch that changes course must validate the existing or newly supplied fee_paid against the NEW course fee.
   Return 200 OK, or 404 if not found.'''
@app.patch("/enrollments/{enrollment_id}")
def patch_enrollment(enrollment_id: str, updated_data: dict):
    enrollments = read_csv_file("enrollments.csv")
    enrollment_to_update = next((e for e in enrollments if e["enrollment_id"] == enrollment_id), None)
    
    if not enrollment_to_update:
        raise HTTPException(status_code=404, detail="Enrollment not found.")
    
    # Validate and update fields if provided
    if "student_name" in updated_data:
        if not validate_studentName(updated_data.get("student_name")):
            raise HTTPException(status_code=400, detail="Invalid student name.")
        enrollment_to_update["student_name"] = updated_data.get("student_name")
    
    if "email" in updated_data:
        is_valid_email, email_message = validate_emailId_and_unique(updated_data.get("email"), "enrollments.csv")
        if not is_valid_email and updated_data.get("email") != enrollment_to_update["email"]:
            raise HTTPException(status_code=400, detail=email_message)
        enrollment_to_update["email"] = updated_data.get("email")
    #A patch that changes course must validate the existing or newly supplied fee_paid against the NEW course fee.
    
    if "course" in updated_data:
        if not validate_course(updated_data.get("course")):
            raise HTTPException(status_code=400, detail="Invalid course name. Must be one of: Python, Playwright, FastAPI.")
        get_fee_paid = updated_data.get("fee_paid", enrollment_to_update.get("fee_paid"))
        is_valid_fee, fee_message = validate_fee_paid(get_fee_paid, updated_data.get("course"))
        if not is_valid_fee:
            raise HTTPException(status_code=400, detail=fee_message)
        status = updated_data.get("status", enrollment_to_update.get("status"))
        is_valid_status, status_message = validate_status(status, get_fee_paid, updated_data.get("course"))
        if not is_valid_status:
            raise HTTPException(status_code=400, detail=status_message)
        enrollment_to_update["course"] = updated_data.get("course")
    
    if "fee_paid" in updated_data:
        is_valid_fee, fee_message = validate_fee_paid(updated_data.get("fee_paid"), enrollment_to_update.get("course"))
        if not is_valid_fee:
            raise HTTPException(status_code=400, detail=fee_message)
        enrollment_to_update["fee_paid"] = updated_data.get("fee_paid")
    
    if "status" in updated_data:
        is_valid_status, status_message = validate_status(updated_data.get("status"), enrollment_to_update.get("fee_paid"), enrollment_to_update.get("course"))
        if not is_valid_status:
            raise HTTPException(status_code=400, detail=status_message)
        
        is_valid_status_change, status_change_message = validate_status_change(enrollment_to_update.get("status"), updated_data.get("status"))
        if not is_valid_status_change:
            raise HTTPException(status_code=400, detail=status_change_message)
        
        enrollment_to_update["status"] = updated_data.get("status")
    
    # Write back to CSV
    fieldnames = enrollment_to_update.keys()
    with open("enrollments.csv", "w", newline="") as f:
        import csv
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(enrollments)

    return {"enrollment": enrollment_to_update}
