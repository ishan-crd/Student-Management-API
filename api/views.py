from rest_framework.decorators import api_view, renderer_classes
from rest_framework.response import Response
from rest_framework.renderers import JSONRenderer
from rest_framework_xml.renderers import XMLRenderer
from rest_framework import status
from .models import Student


# ============================================================
# Helper: compute percentage for a student
# ============================================================
def get_percentage(student):
    marks = student.subjects.values()
    if not marks:
        return 0
    return sum(marks) / len(marks)


# Helper: compute grade from percentage
def get_grade(percentage):
    if percentage >= 80:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 40:
        return "C"
    else:
        return "F"


# ============================================================
# Q1 & Q2: /api/result/<roll>/
# ============================================================
@api_view(["GET"])
def student_result(request, roll):
    # Check format query param
    fmt = request.query_params.get("format", "json")
    if fmt not in ("json", "xml"):
        return Response(
            {"error": f"Invalid format '{fmt}'. Use 'json' or 'xml'."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    # Fetch student
    try:
        student = Student.objects.get(roll=roll)
    except Student.DoesNotExist:
        return Response(
            {"error": f"Student with roll {roll} not found."},
            status=status.HTTP_404_NOT_FOUND,
        )

    # Compute marks info
    subjects = student.subjects
    total_marks = sum(subjects.values())
    percentage = get_percentage(student)
    grade = get_grade(percentage)

    # Compute class rank (rank 1 = highest percentage)
    all_students = Student.objects.all()
    percentages = []
    for s in all_students:
        percentages.append({"roll": s.roll, "percentage": get_percentage(s)})
    # Sort by percentage descending
    percentages.sort(key=lambda x: x["percentage"], reverse=True)
    rank = 1
    for entry in percentages:
        if entry["roll"] == roll:
            break
        rank += 1

    # Build full result
    result = {
        "roll": student.roll,
        "name": student.name,
        "city": student.city,
        "course": student.course,
        "subjects": subjects,
        "total_marks": total_marks,
        "percentage": round(percentage, 2),
        "grade": grade,
        "class_rank": rank,
    }

    # Field filtering: ?fields=name,percentage,subjects.python
    fields_param = request.query_params.get("fields")
    if fields_param:
        requested_fields = [f.strip() for f in fields_param.split(",")]
        filtered_result = {}

        for field in requested_fields:
            if "." in field:
                # Handle nested field like subjects.python
                parts = field.split(".", 1)
                parent = parts[0]
                child = parts[1]
                if parent == "subjects" and child in subjects:
                    if "subjects" not in filtered_result:
                        filtered_result["subjects"] = {}
                    filtered_result["subjects"][child] = subjects[child]
                elif parent == "subjects" and child not in subjects:
                    return Response(
                        {"error": f"Invalid subject '{child}'. Available subjects: {list(subjects.keys())}"},
                        status=status.HTTP_400_BAD_REQUEST,
                    )
                else:
                    return Response(
                        {"error": f"Invalid field '{field}'."},
                        status=status.HTTP_400_BAD_REQUEST,
                    )
            elif field in result:
                filtered_result[field] = result[field]
            else:
                valid_fields = list(result.keys())
                return Response(
                    {"error": f"Invalid field '{field}'. Valid fields: {valid_fields}"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

        return Response(filtered_result)

    return Response(result)


# ============================================================
# Q3 & Q4: /api/performance/
# ============================================================
@api_view(["GET"])
def student_performance(request):
    students = Student.objects.all()

    # Build list with percentage
    student_list = []
    for s in students:
        pct = get_percentage(s)
        student_list.append({
            "roll": s.roll,
            "name": s.name,
            "city": s.city,
            "course": s.course,
            "subjects": s.subjects,
            "percentage": round(pct, 2),
        })

    # Filter by performance level
    performance = request.query_params.get("performance")
    if performance:
        if performance == "good":
            student_list = [s for s in student_list if s["percentage"] >= 75]
        elif performance == "average":
            student_list = [s for s in student_list if 50 <= s["percentage"] <= 74]
        else:
            return Response(
                {"error": f"Invalid performance value '{performance}'. Use 'good' or 'average'."},
                status=status.HTTP_400_BAD_REQUEST,
            )

    # Filter by min_percentage and max_percentage
    min_pct = request.query_params.get("min_percentage")
    max_pct = request.query_params.get("max_percentage")

    if min_pct is not None:
        try:
            min_pct = float(min_pct)
        except ValueError:
            return Response(
                {"error": "min_percentage must be a number."},
                status=status.HTTP_400_BAD_REQUEST,
            )

    if max_pct is not None:
        try:
            max_pct = float(max_pct)
        except ValueError:
            return Response(
                {"error": "max_percentage must be a number."},
                status=status.HTTP_400_BAD_REQUEST,
            )

    if min_pct is not None and max_pct is not None and min_pct > max_pct:
        return Response(
            {"error": "min_percentage cannot be greater than max_percentage."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    if min_pct is not None:
        student_list = [s for s in student_list if s["percentage"] >= min_pct]
    if max_pct is not None:
        student_list = [s for s in student_list if s["percentage"] <= max_pct]

    # Filter by course
    course = request.query_params.get("course")
    if course:
        student_list = [s for s in student_list if s["course"].lower() == course.lower()]

    # No results
    if not student_list:
        return Response({"message": "No matching students found."})

    return Response(student_list)


# ============================================================
# Q5 & Q6: /api/subjects/<roll>/
# ============================================================
@api_view(["GET"])
def student_subjects(request, roll):
    # Fetch student
    try:
        student = Student.objects.get(roll=roll)
    except Student.DoesNotExist:
        return Response(
            {"error": f"Student with roll {roll} not found."},
            status=status.HTTP_404_NOT_FOUND,
        )

    subjects = student.subjects
    subject_names = list(subjects.keys())
    total_subjects = len(subject_names)

    # Determine category
    if total_subjects <= 2:
        category = "Low"
    elif total_subjects <= 4:
        category = "Medium"
    else:
        category = "High"

    sorted_subjects = sorted(subject_names)

    # Full result
    full_result = {
        "roll": student.roll,
        "name": student.name,
        "total_subjects": total_subjects,
        "first_subject": subject_names[0] if subject_names else None,
        "last_subject": subject_names[-1] if subject_names else None,
        "subject_count_category": category,
        "alphabetically_first_subject": sorted_subjects[0] if sorted_subjects else None,
        "alphabetically_last_subject": sorted_subjects[-1] if sorted_subjects else None,
    }

    # Include filtering: ?include=first,last,alpha
    include_param = request.query_params.get("include")
    if include_param:
        include_fields = [f.strip() for f in include_param.split(",")]

        # Map short names to actual field names
        include_map = {
            "first": "first_subject",
            "last": "last_subject",
            "alpha": ["alphabetically_first_subject", "alphabetically_last_subject"],
        }

        valid_includes = list(include_map.keys())
        filtered = {
            "roll": student.roll,
            "name": student.name,
            "total_subjects": total_subjects,
            "subject_count_category": category,
        }

        for inc in include_fields:
            if inc not in include_map:
                return Response(
                    {"error": f"Invalid include value '{inc}'. Valid values: {valid_includes}"},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            mapped = include_map[inc]
            if isinstance(mapped, list):
                for field in mapped:
                    filtered[field] = full_result[field]
            else:
                filtered[mapped] = full_result[mapped]

        return Response(filtered)

    return Response(full_result)


# ============================================================
# Q7 & Q8: /api/students/search/
# ============================================================
@api_view(["GET"])
def student_search(request):
    students = Student.objects.all()

    # Search by name (case-insensitive partial match)
    name = request.query_params.get("name")
    if name:
        students = students.filter(name__icontains=name)

    # Search by city
    city = request.query_params.get("city")
    if city:
        students = students.filter(city__iexact=city)

    # Build student list with percentage
    student_list = []
    for s in students:
        pct = get_percentage(s)
        student_list.append({
            "roll": s.roll,
            "name": s.name,
            "city": s.city,
            "course": s.course,
            "subjects": s.subjects,
            "percentage": round(pct, 2),
        })

    # Sorting: ?sort=name,-roll (- means descending)
    sort_param = request.query_params.get("sort")
    if sort_param:
        sort_fields = [f.strip() for f in sort_param.split(",")]
        valid_sort_fields = ["name", "roll", "city", "course", "percentage"]

        for field in sort_fields:
            clean_field = field.lstrip("-")
            if clean_field not in valid_sort_fields:
                return Response(
                    {"error": f"Invalid sort field '{clean_field}'. Valid fields: {valid_sort_fields}"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

        # Apply sorting (last field has lowest priority, so reverse the list)
        for field in reversed(sort_fields):
            if field.startswith("-"):
                key = field[1:]
                student_list.sort(key=lambda x: x[key], reverse=True)
            else:
                student_list.sort(key=lambda x: x[field])

    # Grouping: ?group_by=course
    group_by = request.query_params.get("group_by")
    if group_by:
        valid_group_fields = ["course", "city"]
        if group_by not in valid_group_fields:
            return Response(
                {"error": f"Invalid group_by field '{group_by}'. Valid fields: {valid_group_fields}"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        grouped = {}
        for s in student_list:
            key = s[group_by]
            if key not in grouped:
                grouped[key] = []
            grouped[key].append(s)

        return Response(grouped)

    # Pagination: ?page=1&limit=2
    page = request.query_params.get("page")
    limit = request.query_params.get("limit")

    if page or limit:
        try:
            page = int(page) if page else 1
            limit = int(limit) if limit else 5
        except ValueError:
            return Response(
                {"error": "page and limit must be integers."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if page < 1 or limit < 1:
            return Response(
                {"error": "page and limit must be positive integers."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        start = (page - 1) * limit
        end = start + limit
        paginated = student_list[start:end]

        return Response({
            "page": page,
            "limit": limit,
            "total_students": len(student_list),
            "total_pages": -(-len(student_list) // limit),  # ceiling division
            "results": paginated,
        })

    return Response(student_list)
