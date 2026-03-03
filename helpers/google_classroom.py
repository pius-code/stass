from core.G_classroom import connect_to_classroom


async def list_all_courses():
    """List all the courses in one's account"""
    service = await connect_to_classroom()
    courses = []
    page_token = None
    while True:
        response = (
            service.courses()
            .list(pageToken=page_token, pageSize=7, courseStates=["ACTIVE"])
            .execute()  # noqa
        )  # noqa
        courses.extend(response.get("courses", []))
        page_token = response.get("nextPageToken", None)
        if not page_token:
            break

    stripped_courses = [
        {
            "id": c["id"],
            "name": c["name"],
            "creationTime": c["creationTime"],
            "updateTime": c["updateTime"],
            "courseState": c["courseState"],
            "alternateLink": c["alternateLink"],
        }
        for c in courses
    ]
    return stripped_courses


async def get_course_by_id(course_id: str):
    """Get a course by its ID"""
    service = await connect_to_classroom()  # type: ignore
    try:
        course = service.courses().get(id=course_id).execute()  # noqa
        return course
    except Exception as e:
        print(f"An error occurred while fetching the course: {e}")
        return None


async def Get_a_course_assignments_by_id(course_id: str):
    """Get the assignments of a course by its ID"""
    service = await connect_to_classroom()  # type: ignore
    materials = []
    page_token = None
    while True:
        response = (
            service.courses()
            .courseWork()
            .list(courseId=course_id, pageToken=page_token, pageSize=7)
            .execute()
        )
        materials.extend(response.get("courseWork", []))
        page_token = response.get("nextPageToken", None)
        if not page_token:
            break

    stripped_assignments = [
        {
            "id": c["id"],
            "courseId": c["courseId"],
            "title": c["title"],
            "description": c.get("description", ""),
            "creationTime": c["creationTime"],
            "updateTime": c["updateTime"],
            "courseState": c["state"],
            "dueDate": c.get("dueDate", ""),
            "dueTime": c.get("dueTime", ""),
            "alternateLink": c["alternateLink"],
            "materials": [
                {
                    "title": m.get("driveFile", {})
                    .get("driveFile", {})
                    .get("title", ""),
                    "alternateLink": m.get("driveFile", {})
                    .get("driveFile", {})
                    .get("alternateLink", ""),
                }
                for m in c.get("materials", [])
                if "driveFile" in m  # Only include drive files
            ],
        }
        for c in materials
    ]

    return stripped_assignments


async def Get_a_course_materials_by_id(course_id: str):
    """Get the materials(pdf,books,youtube,docs) of a course by its ID"""
    service = await connect_to_classroom()  # type: ignore
    materials = []
    page_token = None
    while True:
        response = (
            service.courses()
            .courseWorkMaterials()
            .list(courseId=course_id, pageToken=page_token, pageSize=7)
            .execute()
        )
        materials.extend(response.get("courseWorkMaterial", []))
        page_token = response.get("nextPageToken", None)
        if not page_token:
            break

    stripped_materials = [
        {
            "id": c["id"],
            "courseId": c["courseId"],
            "title": c["title"],
            "description": c.get("description", ""),
            "creationTime": c["creationTime"],
            "updateTime": c["updateTime"],
            "courseState": c["state"],
            "dueDate": c.get("dueDate", ""),
            "dueTime": c.get("dueTime", ""),
            "alternateLink": c["alternateLink"],
            "materials": [
                {
                    "title": m.get("driveFile", {})
                    .get("driveFile", {})
                    .get("title", ""),
                    "alternateLink": m.get("driveFile", {})
                    .get("driveFile", {})
                    .get("alternateLink", ""),
                }
                for m in c.get("materials", [])
                if "driveFile" in m  # Only include drive files
            ],
        }
        for c in materials
    ]

    return stripped_materials
