import json
from typing import List, Dict, Any
from config.config import Config
from utils.database import load_campus_data

def get_campus_context() -> str:
    """Builds a contextual prompt injecting campus notice, event, and timetable records."""
    campus_data = load_campus_data()
    
    stats = campus_data.get("campus_stats", {})
    notices = campus_data.get("notices", [])
    events = campus_data.get("events", [])
    timetable = campus_data.get("timetable", [])
    
    # Format Notices
    notices_str = "\n".join([
        f"- [{n.get('category', 'Notice')}] {n.get('title')}: {n.get('content')} (Posted on: {n.get('date')} by {n.get('posted_by')})" 
        for n in notices
    ])
    
    # Format Events
    events_str = "\n".join([
        f"- {e.get('title')} on {e.get('date')} at {e.get('time')} in {e.get('venue')}. Description: {e.get('description')}" 
        for e in events
    ])
    
    # Format Timetable
    timetable_str = "\n".join([
        f"- {t.get('day')} at {t.get('time')}: {t.get('course')} ({t.get('code')}) taught by {t.get('instructor')} in {t.get('room')}" 
        for t in timetable
    ])
    
    context = f"""You are the Smart Campus AI Assistant. You have access to real-time university database records:

--- CAMPUS STATISTICS ---
- Total Enrolled Students: {stats.get('total_students', 0)}
- Total Faculty Members: {stats.get('total_faculty', 0)}
- Average Overall Attendance: {stats.get('average_attendance', 0)}%
- Number of Active Courses: {stats.get('active_courses', 0)}

--- DOCKET & ANNOUNCEMENTS (NOTICES) ---
{notices_str if notices_str else "No current announcements."}

--- UPCOMING EVENTS ---
{events_str if events_str else "No upcoming events scheduled."}

--- CLASS TIMETABLE SCHEDULE ---
{timetable_str if timetable_str else "Timetable is not published yet."}

--- INSTRUCTIONS ---
Use the above details to answer any questions. Be concise, professional, friendly, and helpful. 
If the user asks about something unrelated to the campus or not contained in the logs, try your best to answer generally, but prefer referencing the campus data when applicable.
"""
    return context

def query_ai_assistant(user_prompt: str, history: List[Dict[str, str]]) -> str:
    """Queries the configured LLM API using a fallback pipeline, returning a string response."""
    system_context = get_campus_context()
    
    # 1. Try Gemini
    if Config.GEMINI_API_KEY:
        try:
            import google.generativeai as genai
            genai.configure(api_key=Config.GEMINI_API_KEY)
            model = genai.GenerativeModel('gemini-1.5-flash')
            
            # Format history for Gemini API
            # Gemini chat expects content roles
            chat = model.start_chat(history=[])
            # Send system instruction by prepending it to the prompt or passing it in model init
            # Since system instruction is supported:
            model_with_system = genai.GenerativeModel(
                'gemini-1.5-flash',
                system_instruction=system_context
            )
            chat = model_with_system.start_chat()
            
            # Replay history
            for h in history[:-1]:
                # Simply passing message history if needed
                pass
                
            response = chat.send_message(user_prompt)
            return response.text
        except Exception as e:
            print(f"Gemini API execution failed: {e}. Falling back to next LLM...")

    # 2. Try OpenAI
    if Config.OPENAI_API_KEY:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=Config.OPENAI_API_KEY)
            
            messages = [{"role": "system", "content": system_context}]
            for h in history:
                messages.append({"role": h["role"], "content": h["content"]})
            messages.append({"role": "user", "content": user_prompt})
            
            completion = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages,
                max_tokens=500
            )
            return completion.choices[0].message.content
        except Exception as e:
            print(f"OpenAI API execution failed: {e}. Falling back to next LLM...")

    # 3. Try Groq
    if Config.GROQ_API_KEY:
        try:
            from groq import Groq
            client = Groq(api_key=Config.GROQ_API_KEY)
            
            messages = [{"role": "system", "content": system_context}]
            for h in history:
                messages.append({"role": h["role"], "content": h["content"]})
            messages.append({"role": "user", "content": user_prompt})
            
            completion = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=messages,
                max_tokens=500
            )
            return completion.choices[0].message.content
        except Exception as e:
            print(f"Groq API execution failed: {e}. Falling back to next LLM...")

    # 4. Try Anthropic
    if Config.ANTHROPIC_API_KEY:
        try:
            from anthropic import Anthropic
            client = Anthropic(api_key=Config.ANTHROPIC_API_KEY)
            
            # Anthropic handles system instructions separately
            messages = []
            for h in history:
                messages.append({"role": h["role"], "content": h["content"]})
            messages.append({"role": "user", "content": user_prompt})
            
            completion = client.messages.create(
                model="claude-3-5-sonnet-20240620",
                max_tokens=500,
                system=system_context,
                messages=messages
            )
            return completion.content[0].text
        except Exception as e:
            print(f"Anthropic API execution failed: {e}. Falling back to mock client...")

    # 5. Local Rule-Based Mock Chatbot Fallback
    return rule_based_mock_chatbot(user_prompt)

def rule_based_mock_chatbot(user_prompt: str) -> str:
    """Fallback local chatbot checking simple regex rules against campus database."""
    query = user_prompt.lower()
    campus_data = load_campus_data()
    
    if "notice" in query or "announcement" in query or "news" in query:
        notices = campus_data.get("notices", [])
        if not notices:
            return "There are no current announcements posted on the notice board."
        reply = "Here are the latest campus notices:\n\n"
        for idx, n in enumerate(notices[:3]):
            reply += f"📢 **{n['title']}** ({n['category']}) - *{n['date']}*\n{n['content']}\n\n"
        return reply
        
    if "event" in query or "seminar" in query or "hackathon" in query:
        events = campus_data.get("events", [])
        if not events:
            return "There are no upcoming events scheduled at the moment."
        reply = "Here are the upcoming events on campus:\n\n"
        for e in events:
            reply += f"📅 **{e['title']}**\n- **Time:** {e['time']} on {e['date']}\n- **Venue:** {e['venue']}\n- *{e['description']}*\n\n"
        return reply

    if "timetable" in query or "schedule" in query or "class" in query:
        timetable = campus_data.get("timetable", [])
        if not timetable:
            return "The college class schedule is not available."
        reply = "Here is the class timetable for the week:\n\n"
        # Group by day
        schedule_by_day = {}
        for item in timetable:
            day = item['day']
            if day not in schedule_by_day:
                schedule_by_day[day] = []
            schedule_by_day[day].append(item)
            
        for day, items in schedule_by_day.items():
            reply += f"🗓️ **{day}**\n"
            for it in items:
                reply += f"  - `{it['time']}`: {it['course']} ({it['code']}) in **{it['room']}**\n"
            reply += "\n"
        return reply

    if "attendance" in query:
        stats = campus_data.get("campus_stats", {})
        return f"The current overall average student attendance across all departments is **{stats.get('average_attendance')}%**. You can check your individual course records on the *Attendance* page."

    if "faculty" in query or "teacher" in query or "professor" in query:
        faculties = campus_data.get("faculty", [])
        reply = "Here is our listed campus faculty contact index:\n\n"
        for f in faculties:
            reply += f"🧑‍🏫 **{f['name']}** - {f['designation']} ({f['department']})\n  - 📧 Email: {f['email']}\n  - 🏢 Office: {f['office']}\n\n"
        return reply

    if "student" in query:
        stats = campus_data.get("campus_stats", {})
        return f"Currently, there are **{stats.get('total_students')}** students registered across all departments."

    return (
        "🤖 **[Local AI Sandbox]** I am running in Offline Sandbox mode since no cloud LLM API keys are configured in `.env`.\n\n"
        "I can answer questions regarding:\n"
        "1. **Notices** (e.g. 'What are the current notices?')\n"
        "2. **Events** (e.g. 'Any upcoming seminars?')\n"
        "3. **Timetables** (e.g. 'Show me the Monday schedule')\n"
        "4. **Faculty** (e.g. 'Who teaches CSE?')\n"
        "5. **Stats** (e.g. 'How many students are enrolled?')\n\n"
        "To enable fully conversational intelligence, please configure `OPENAI_API_KEY` or `GEMINI_API_KEY` in your `.env` file!"
    )
