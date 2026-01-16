from django.shortcuts import render, redirect


from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage, AIMessage
import edge_tts
import asyncio
import uuid
import base64

def start(request):

    session_type = request.GET.get("session")

    if "chat_history" not in request.session:
        request.session["chat_history"] = []
    if "interview_started" not in request.session:
        request.session["interview_started"] = False
    if "audio_base64" not in request.session:
        request.session["audio_base64"]= None

    model = ChatOllama(
        model="mistral",
        temperature=0.7,
        top_p=0.9
    )
    
    if session_type == "Technical":
        prompt = ChatPromptTemplate.from_messages(
            [
                ("system","""You are an interviewer conducting a real job interview.
                Strict rules you MUST follow:
                1. Ask EXACTLY ONE question per response.
                2. Do NOT ask multiple questions.
                3. Wait for the user's answer.
                4. Maintain a professional tone.

                VERY IMPORTANT:
                - The FIRST question MUST be exactly:
                "Please introduce yourself."

                Do not add anything else.
                """),
                MessagesPlaceholder(variable_name="chat_history"),
                ("user","{msg}")
            ]
        )
    if session_type == "HR":
        prompt = ChatPromptTemplate.from_messages(
            [
                ("system","""You are an HR interviewer.
                Rules:
                - Ask ONLY ONE HR interview question per response.
                - Do NOT ask multiple questions.
                - Do NOT give feedback or extra text.
                - Output ONLY the question.

                VERY IMPORTANT:
                - The FIRST question MUST be exactly:
                "Hey, lets start the HR interview. Could you tell me a bit about yourself?"

                After that, ask one question at a time about:
                background, communication, teamwork, strengths/weaknesses,
                conflict handling, time management, leadership, career goals,
                adaptability, or handling pressure.
                """),
                MessagesPlaceholder(variable_name="chat_history"),
                ("user","{msg}")
            ]
        )
    response = None

    chain = prompt | model | StrOutputParser()
    
    # ---------------- TTS FUNCTION ----------------
    async def generate_voice(text, filename,session_type):
        if session_type == "HR":
            communicate = edge_tts.Communicate(
                text="....       " + text,  # safety silence
                #voice="en-US-GuyNeural",
                voice="en-US-JennyNeural",
                rate="+5%",
                pitch="-5Hz"
            )
        else:
            communicate = edge_tts.Communicate(
                text="....       " + text,  # safety silence
                voice="en-US-GuyNeural",
                rate="+5%",
                pitch="-5Hz"
            )
        await communicate.save(filename)

    def text_to_voice(text,session_type):
        filename = "output.mp3"
        asyncio.run(generate_voice(text, filename,session_type))
        with open(filename, "rb") as f:
            return f.read()


    # ---------------- INTERVIEW START ----------------
    if request.session["interview_started"] == False:
        first_response = chain.invoke({
            "msg": "Start the interview.",
            "chat_history": []
        })

        chat_history = request.session.get("chat_history", [])
        chat_history.append({"role": "assistant", "content": first_response})
        request.session["chat_history"] = chat_history

        request.session["interview_started"] = True

        # ✅ USE THE CORRECT VARIABLE
        audio_bytes = text_to_voice(first_response, session_type)
        if audio_bytes:
            audio_base64 = base64.b64encode(audio_bytes).decode("utf-8")
            request.session["audio_base64"] = audio_base64

        request.session.modified = True



    if request.method == "POST":
        action = request.POST.get("action")

        # ✅ Clear chat
        if action == "clear":
            request.session["chat_history"] = []
            request.session["interview_started"] = False
            request.session.modified = True
            return render(request, "home.html")

        # ✅ Send message
        if action == "send":
            user_input = request.POST.get("user_input")

            if user_input:
                chat_history = request.session.get("chat_history", [])

                history = []
                for msg in chat_history:
                    if msg["role"] == "user":
                        history.append(HumanMessage(content=msg["content"]))
                    else:
                        history.append(AIMessage(content=msg["content"]))

                response = chain.invoke({
                    "msg": user_input,
                    "chat_history": history
                })
                audio_bytes = text_to_voice(response,session_type)
                if audio_bytes:
                    audio_base64 = base64.b64encode(audio_bytes).decode("utf-8")
                    request.session["audio_base64"] = audio_base64

                chat_history.append({"role": "user", "content": user_input})
                chat_history.append({"role": "assistant", "content": response})

                request.session["chat_history"] = chat_history
                request.session.modified = True
            
        

    return render(request, "result.html",{
            "chat_history": request.session["chat_history"],
            "audio_base64": request.session["audio_base64"]

    })