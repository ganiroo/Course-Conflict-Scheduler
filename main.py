from typing import List, Dict, Tuple
def process_course_requests(course_catalog: Dict[str, Tuple[int,int]],student_requests:List[str]) -> Tuple[List[str],List[str]]:

    """
    Processes student course requests and identifies scheduling conflicts.
    
    Args:
        course_catalog: A dictionary mapping course codes to (start_time, end_time).
        student_requests: A list of course codes the student wishes to take.
        
    Returns:
        A tuple containing (accepted_courses, rejected_courses).
    """
    accepted_courses = []
    rejected_courses = []
    
    
    for course in student_requests:        
# with this loop we make sure the function runs once for each item.
        if course not in course_catalog:
#check for invalid courses that are not in the course catalog
            rejected_courses.append(f"Cannot register for {course}: Course does not exist.")
            continue
            
        start_time,end_time = course_catalog[course]
        overlap = False

        for existing_course in accepted_courses:
#with this loop we only compare hours of courses with courses that are in the schedule.
            accepted_start_time,accepted_end_time = course_catalog[existing_course]

            if not (end_time<= accepted_start_time or start_time>= accepted_end_time):
#This checks if a course is completely before or after a cours that's already in the schedule.
#It handles cases where classes touch but do not overlap.
                rejected_courses.append(f"Cannot register for {course}: time conflict with {existing_course}.")
                overlap = True
                break
#Breaks out of the loop to iterate through the next course in student_requests.
        if not overlap:
                accepted_courses.append(course) 

    return (accepted_courses,rejected_courses)

if __name__ == "__main__":
# Example Catalog: Times represented in 24h format (e.g., 900 for 9:00 AM)
    catalog = {
        "AIN1001": (900, 1030),
        "MAT1051": (1000, 1130),
        "PHY1001": (1200, 1330),
        "ENG1004": (1300, 1430)
    }
    
    requests = ["AIN1001", "MAT1051", "PHY1001", "ENG1004", "ART1001"]
    
    accepted, rejected = process_course_requests(catalog, requests)
    
    print("--- Registration Report ---")
    print(f"Accepted: {', '.join(accepted)}")
    print("Rejections:")
    for r in rejected:
        print(f" - {r}")
         
