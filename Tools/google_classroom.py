from core.fastmcp import mcp
from helpers.google_classroom import list_all_courses
import logging
from helpers.google_classroom import get_course_by_id


@mcp.tool
async def list_all_user_courses():
    """List all the courses that a user is taking"""
    courses = await list_all_courses()
    logging.info(f"Courses: {courses}")
    if not courses:
        return "No courses found."
    return courses


@mcp.tool
async def get_course_by_id_tool(course_id: str):
    """Get a specific course by its ID"""
    course = await get_course_by_id(course_id)
    if not course:
        return f"No course found with ID: {course_id}"
    return course
