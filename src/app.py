from retriever import get_relevant_docs
import re


#  EXTRACT COURSES

def extract_courses(text):
    return re.findall(r'CS\d+', text.upper())

#  EXTRACT PREREQUISITE

def extract_prereq(context, course):
    lines = context.split("\n")
    for i in range(len(lines)):
        if course and course in lines[i]:
            for j in range(i, min(i+3, len(lines))):
                if "Prerequisites" in lines[j]:
                    return lines[j].split(":")[-1].strip()
    return None

#  MAIN FUNCTION
def generate_answer(query):
    docs = get_relevant_docs(query)

    if not docs:
        return "Answer:\nNo relevant data found."

    context = "\n".join([doc.page_content for doc in docs])
    q = query.lower()

    # 🔹 PREREQUISITE CHECK

    if "can i take" in q:
        courses = extract_courses(query)

        if len(courses) == 0:
            return "Answer:\nPlease specify course."

        target = courses[0]
        completed = courses[1:]

        prereq = extract_prereq(context, target)

        if not prereq:
            return "Answer:\nCould not find prerequisite."

        if prereq == "None" or prereq in completed:
            return f"Answer:\nEligible\n\nWhy:\n{target} requires {prereq}"
        else:
            return f"Answer:\nNot Eligible\n\nWhy:\n{target} requires {prereq}"

    #  COURSE PLANNING
    
    if "suggest" in q or "plan" in q:
        completed = extract_courses(query)

        if not completed:
            return "Answer:\nProvide completed courses."

        recommended = []
        lines = context.split("\n")

        for i in range(len(lines)):
            if "Course:" in lines[i]:
                course_line = lines[i]
                name = extract_courses(course_line)

                for j in range(i, min(i+3, len(lines))):
                    if "Prerequisites" in lines[j]:
                        prereq = lines[j].split(":")[-1].strip()
                        if prereq in completed:
                            recommended.append(course_line.split("Course:")[-1].strip())

        # remove duplicates + remove already completed
        recommended = list(set(recommended))
        recommended = [c for c in recommended if extract_courses(c)[0] not in completed]

        if not recommended:
            return "Answer:\nNo suitable courses found."

        result = "\n".join(recommended)
        return f"Answer:\nRecommended Courses:\n{result}"

    # 🔹 DEFAULT (SMART EXTRACTION)

    lines = context.split("\n")

    for line in lines:
        if any(word in line.lower() for word in q.split()):
            return f"Answer:\n{line.strip()}"

    return "Answer:\nInformation retrieved from catalog."


#  LOOP

while True:
    q = input("Ask your question: ")
    if q.lower() == "exit":
        break
    print(generate_answer(q))