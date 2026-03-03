from core.fastmcp import mcp
from helpers.google_classroom import list_all_courses
import logging
from helpers.google_classroom import (
    get_course_by_id,
    Get_a_course_assignments_by_id,
    Get_a_course_materials_by_id,
)  # noqa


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


@mcp.tool
async def get_course_assignments_and_info_by_id(course_id: str):
    """Get the assignments and information about a course of a specific course by its ID, example, can be used to get  deadlines, notifications about a particular course. Use only when user requests for assignments"""  # noqa
    assignments = await Get_a_course_assignments_by_id(course_id)
    if not assignments:
        return f"No assignments found for course with ID: {course_id}"
    return assignments


@mcp.tool
async def get_course_materials_and_info_by_id(course_id: str):
    """Get the materials  of a specific course by its ID, example, Use only when the user requests for materials"""  # noqa
    materials = await Get_a_course_materials_by_id(course_id)
    if not materials:
        return f"No materials found for course with ID: {course_id}"
    return materials
