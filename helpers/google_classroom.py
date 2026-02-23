from core.G_classroom import connect_to_classroom


async def list_all_courses():
    """List all the courses in one's account"""
    service = await connect_to_classroom()
    courses = []
    page_token = None
    while True:
        response = (
            service.courses().list(pageToken=page_token, pageSize=7).execute()  # noqa
        )  # noqa
        courses.extend(response.get("courses", []))
        page_token = response.get("nextPageToken", None)
        if not page_token:
            break
    return courses


async def get_course_by_id(course_id: str):
    """Get a course by its ID"""
    service = await connect_to_classroom()
    try:
        course = service.courses().get(id=course_id).execute()  # noqa
        return course
    except Exception as e:
        print(f"An error occurred while fetching the course: {e}")
        return None


# async def get_course(course_id: str):
#     """Get a course by its ID"""
#     service = await connect_to_classroom()
#     try:
#         course = service.courses().get(id=course_id).execute()  # noqa
#         return course
#     except Exception as e:
#         print(f"An error occurred while fetching the course: {e}")
#         return None
